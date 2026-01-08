const BASE_URL = '/api/v1';

let currentConversationId = localStorage.getItem('current_conv_id') || null;

window.onload = async () => {
    if (currentConversationId) {
        loadLocalHistory();
    }
    await refreshConversationList();
    if (!currentConversationId) {
        await startNewConversation();
    }
};

async function refreshConversationList() {
    try {
        const response = await fetch(`${BASE_URL}/conversation`);
        const data = await response.json();
        const listDiv = document.getElementById('conversation-list');
        listDiv.innerHTML = '';

        data.conversations.forEach(id => {
            const item = document.createElement('div');
            item.className = `conv-item ${id === currentConversationId ? 'active' : ''}`;

            const textSpan = document.createElement('span');
            textSpan.innerText = `Journey ${id.substring(0, 5)}`;
            textSpan.style.flexGrow = "1";
            textSpan.onclick = () => switchConversation(id);

            const delBtn = document.createElement('button');
            delBtn.className = 'delete-btn';
            delBtn.innerHTML = '&times;';
            delBtn.onclick = (e) => {
                e.stopPropagation();
                deleteConversation(id);
            };

            item.appendChild(textSpan);
            item.appendChild(delBtn);
            listDiv.appendChild(item);
        });
    } catch (err) {
        console.error("Failed to fetch conversations", err);
    }
}

async function startNewConversation() {
    try {
        const response = await fetch(`${BASE_URL}/conversation/new`, { method: 'POST' });
        const data = await response.json();

        currentConversationId = data.conversation_id;
        localStorage.setItem('current_conv_id', currentConversationId);

        // Clear messages and show welcome
        document.getElementById('messages').innerHTML =
            '<div class="message ai-message">A new journey begins! What Pokémon shall we discuss?</div>';

        await refreshConversationList();
    } catch (err) {
        console.error("Error starting conversation", err);
    }
}

async function deleteConversation(id) {
    if (!confirm("Release this conversation?")) return;

    try {
        const response = await fetch(`${BASE_URL}/conversation/${id}`, { method: 'DELETE' });

        if (response.ok) {
            localStorage.removeItem(`history_${id}`);

            // Get the updated list from the server to check count
            const listResp = await fetch(`${BASE_URL}/conversation`);
            const listData = await listResp.json();
            const remainingCount = listData.conversations.length;

            if (id === currentConversationId) {
                localStorage.removeItem('current_conv_id');

                if (remainingCount === 0) {
                    await startNewConversation();
                } else {
                    const nextId = listData.conversations[0];
                    await switchConversation(nextId);
                }
            } else {
                await refreshConversationList();
            }
        }
    } catch (err) {
        console.error("Failed to delete.", err);
    }
}
async function switchConversation(id) {
    if (id === currentConversationId) return;
    currentConversationId = id;
    localStorage.setItem('current_conv_id', id);
    loadLocalHistory();
    refreshConversationList();
}

async function sendMessage() {
    const input = document.getElementById('user-input');
    const text = input.value.trim();
    if (!text) return;

    const activeIdAtStart = currentConversationId;
    appendMessage('user', text);
    input.value = '';

    const typingIndicator = document.getElementById('typing-indicator');
    typingIndicator.style.display = 'block';

    try {
        const response = await fetch(`${BASE_URL}/agent/prompt`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ query: text, conversation_id: currentConversationId })
        });

        const data = await response.json();
        typingIndicator.style.display = 'none';

        if (activeIdAtStart !== currentConversationId) return;

        // Uses 'answer' and 'thoughts' from PromptResponse dataclass
        appendMessage('ai', data.answer, data.thoughts);
        saveLocalHistory(text, data.answer, data.thoughts);
    } catch (err) {
        typingIndicator.style.display = 'none';
        appendMessage('ai', "Error: The PC system is undergoing maintenance.");
    }
}

function appendMessage(sender, text, thoughts = []) {
    const msgDiv = document.createElement('div');
    msgDiv.className = `message ${sender}-message`;

    const textContainer = document.createElement('div');
    textContainer.innerHTML = marked.parse(text); 
    msgDiv.appendChild(textContainer);

    // Render thoughts if present
    if (sender === 'ai' && thoughts && thoughts.length > 0) {
        const details = document.createElement('details');
        details.className = 'thought-section';
        const summary = document.createElement('summary');
        summary.innerText = "Thoughts";

        const list = document.createElement('ul');
        thoughts.forEach(t => {
            const li = document.createElement('li');
            li.innerText = t;
            list.appendChild(li);
        });

        details.appendChild(summary);
        details.appendChild(list);
        msgDiv.appendChild(details);
    }

    const container = document.getElementById('messages');
    container.appendChild(msgDiv);
    container.scrollTop = container.scrollHeight;
}

function handleKeyPress(e) {
    if (e.key === 'Enter') sendMessage();
}

function saveLocalHistory(query, answer, thoughts) {
    let history = JSON.parse(localStorage.getItem(`history_${currentConversationId}`)) || [];
    history.push({ query, answer, thoughts });
    localStorage.setItem(`history_${currentConversationId}`, JSON.stringify(history));
}

function loadLocalHistory() {
    let history = JSON.parse(localStorage.getItem(`history_${currentConversationId}`)) || [];
    const container = document.getElementById('messages');
    container.innerHTML = '';

    if (history.length === 0) {
        container.innerHTML = '<div class="message ai-message">Welcome back, Trainer!</div>';
    } else {
        history.forEach(item => {
            appendMessage('user', item.query);
            appendMessage('ai', item.answer, item.thoughts);
        });
    }
}