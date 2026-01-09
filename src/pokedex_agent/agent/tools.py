import json
from typing import Union, Any
from pokebase import loaders


def _format_response(data: Any) -> str:
    """Convert API response to LLM-readable format."""
    if hasattr(data, "__dict__"):
        return json.dumps(data.__dict__, indent=2, default=str)
    return json.dumps(data, indent=2, default=str)


def get_berry(id_or_name: Union[int, str]) -> str:
    """
    Look up information about a berry.

    Args:
        id_or_name: ID or name of the berry (e.g., 1 or "cheri")

    Returns:
        String containing berry information including name, growth time,
        firmness, flavors, size, and effects.
    """
    try:
        result = loaders.berry(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching berry: {str(e)}"


def get_berry_firmness(id_or_name: Union[int, str]) -> str:
    """
    Look up berry firmness category.

    Args:
        id_or_name: ID or name of the firmness (e.g., 1 or "very-soft")

    Returns:
        String containing firmness information and berries with that firmness.
    """
    try:
        result = loaders.berry_firmness(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching berry firmness: {str(e)}"


def get_berry_flavor(id_or_name: Union[int, str]) -> str:
    """
    Look up berry flavor information.

    Args:
        id_or_name: ID or name of the flavor (e.g., 1 or "spicy")

    Returns:
        String containing flavor information and associated berries.
    """
    try:
        result = loaders.berry_flavor(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching berry flavor: {str(e)}"


def get_contest_type(id_or_name: Union[int, str]) -> str:
    """
    Look up contest type information.

    Args:
        id_or_name: ID or name of the contest type (e.g., 1 or "cool")

    Returns:
        String containing contest type details and associated moves.
    """
    try:
        result = loaders.contest_type(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching contest type: {str(e)}"


def get_contest_effect(id_: int) -> str:
    """
    Look up contest effect information.

    Args:
        id_: ID of the contest effect

    Returns:
        String containing effect description and appeal/jam values.
    """
    try:
        result = loaders.contest_effect(id_)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching contest effect: {str(e)}"


def get_super_contest_effect(id_: int) -> str:
    """
    Look up super contest effect information.

    Args:
        id_: ID of the super contest effect

    Returns:
        String containing effect description and appeal value.
    """
    try:
        result = loaders.super_contest_effect(id_)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching super contest effect: {str(e)}"


def get_encounter_method(id_or_name: Union[int, str]) -> str:
    """
    Look up encounter method information.

    Args:
        id_or_name: ID or name of the method (e.g., 1 or "walk")

    Returns:
        String containing encounter method details.
    """
    try:
        result = loaders.encounter_method(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching encounter method: {str(e)}"


def get_encounter_condition(id_or_name: Union[int, str]) -> str:
    """
    Look up encounter condition information.

    Args:
        id_or_name: ID or name of the condition (e.g., 1 or "swarm")

    Returns:
        String containing condition details and values.
    """
    try:
        result = loaders.encounter_condition(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching encounter condition: {str(e)}"


def get_encounter_condition_value(id_or_name: Union[int, str]) -> str:
    """
    Look up encounter condition value information.

    Args:
        id_or_name: ID or name of the condition value

    Returns:
        String containing condition value details.
    """
    try:
        result = loaders.encounter_condition_value(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching encounter condition value: {str(e)}"


def get_evolution_chain(id_: int) -> str:
    """
    Look up evolution chain information.

    Args:
        id_: ID of the evolution chain

    Returns:
        String containing complete evolution chain details.
    """
    try:
        result = loaders.evolution_chain(id_)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching evolution chain: {str(e)}"


def get_evolution_trigger(id_or_name: Union[int, str]) -> str:
    """
    Look up evolution trigger information.

    Args:
        id_or_name: ID or name of the trigger (e.g., 1 or "level-up")

    Returns:
        String containing trigger details and associated Pokémon species.
    """
    try:
        result = loaders.evolution_trigger(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching evolution trigger: {str(e)}"


def get_generation(id_or_name: Union[int, str]) -> str:
    """
    Look up generation information.

    Args:
        id_or_name: ID or name of the generation (e.g., 1 or "generation-i")

    Returns:
        String containing generation details, regions, and species introduced.
    """
    try:
        result = loaders.generation(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching generation: {str(e)}"


def get_pokedex(id_or_name: Union[int, str]) -> str:
    """
    Look up Pokédex information.

    Args:
        id_or_name: ID or name of the Pokédex (e.g., 1 or "national")

    Returns:
        String containing Pokédex details and entries.
    """
    try:
        result = loaders.pokedex(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching pokedex: {str(e)}"


def get_version(id_or_name: Union[int, str]) -> str:
    """
    Look up game version information.

    Args:
        id_or_name: ID or name of the version (e.g., 1 or "red")

    Returns:
        String containing version details.
    """
    try:
        result = loaders.version(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching version: {str(e)}"


def get_version_group(id_or_name: Union[int, str]) -> str:
    """
    Look up version group information.

    Args:
        id_or_name: ID or name of the version group (e.g., 1 or "red-blue")

    Returns:
        String containing version group details.
    """
    try:
        result = loaders.version_group(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching version group: {str(e)}"


def get_item(id_or_name: Union[int, str]) -> str:
    """
    Look up item information.

    Args:
        id_or_name: ID or name of the item (e.g., 1 or "master-ball")

    Returns:
        String containing item details, effects, and cost.
    """
    try:
        result = loaders.item(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching item: {str(e)}"


def get_item_attribute(id_or_name: Union[int, str]) -> str:
    """
    Look up item attribute information.

    Args:
        id_or_name: ID or name of the attribute (e.g., 1 or "countable")

    Returns:
        String containing attribute details and associated items.
    """
    try:
        result = loaders.item_attribute(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching item attribute: {str(e)}"


def get_item_category(id_or_name: Union[int, str]) -> str:
    """
    Look up item category information.

    Args:
        id_or_name: ID or name of the category (e.g., 1 or "stat-boosts")

    Returns:
        String containing category details and items in that category.
    """
    try:
        result = loaders.item_category(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching item category: {str(e)}"


def get_item_fling_effect(id_or_name: Union[int, str]) -> str:
    """
    Look up item fling effect information.

    Args:
        id_or_name: ID or name of the fling effect

    Returns:
        String containing fling effect details.
    """
    try:
        result = loaders.item_fling_effect(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching item fling effect: {str(e)}"


def get_item_pocket(id_or_name: Union[int, str]) -> str:
    """
    Look up item pocket information.

    Args:
        id_or_name: ID or name of the pocket (e.g., 1 or "misc")

    Returns:
        String containing pocket details and categories.
    """
    try:
        result = loaders.item_pocket(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching item pocket: {str(e)}"


def get_machine(id_: int) -> str:
    """
    Look up TM/HM machine information.

    Args:
        id_: ID of the machine

    Returns:
        String containing machine details, move, and version group.
    """
    try:
        result = loaders.machine(id_)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching machine: {str(e)}"


def get_move(id_or_name: Union[int, str]) -> str:
    """
    Look up move information.

    Args:
        id_or_name: ID or name of the move (e.g., 1 or "pound")

    Returns:
        String containing move details including type, power, accuracy,
        PP, effects, and learn methods.
    """
    try:
        result = loaders.move(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching move: {str(e)}"


def get_move_ailment(id_or_name: Union[int, str]) -> str:
    """
    Look up move ailment information.

    Args:
        id_or_name: ID or name of the ailment (e.g., 1 or "paralysis")

    Returns:
        String containing ailment details and associated moves.
    """
    try:
        result = loaders.move_ailment(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching move ailment: {str(e)}"


def get_move_battle_style(id_or_name: Union[int, str]) -> str:
    """
    Look up move battle style information.

    Args:
        id_or_name: ID or name of the battle style

    Returns:
        String containing battle style details.
    """
    try:
        result = loaders.move_battle_style(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching move battle style: {str(e)}"


def get_move_category(id_or_name: Union[int, str]) -> str:
    """
    Look up move category information.

    Args:
        id_or_name: ID or name of the category

    Returns:
        String containing category details and associated moves.
    """
    try:
        result = loaders.move_category(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching move category: {str(e)}"


def get_move_damage_class(id_or_name: Union[int, str]) -> str:
    """
    Look up move damage class information.

    Args:
        id_or_name: ID or name of the damage class (e.g., 1 or "physical")

    Returns:
        String containing damage class details and associated moves.
    """
    try:
        result = loaders.move_damage_class(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching move damage class: {str(e)}"


def get_move_learn_method(id_or_name: Union[int, str]) -> str:
    """
    Look up move learn method information.

    Args:
        id_or_name: ID or name of the learn method (e.g., 1 or "level-up")

    Returns:
        String containing learn method details.
    """
    try:
        result = loaders.move_learn_method(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching move learn method: {str(e)}"


def get_move_target(id_or_name: Union[int, str]) -> str:
    """
    Look up move target information.

    Args:
        id_or_name: ID or name of the target (e.g., 1 or "specific-move")

    Returns:
        String containing target details and associated moves.
    """
    try:
        result = loaders.move_target(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching move target: {str(e)}"


def get_location(id_: int) -> str:
    """
    Look up location information.

    Args:
        id_: ID of the location

    Returns:
        String containing location details, region, and areas.
    """
    try:
        result = loaders.location(id_)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching location: {str(e)}"


def get_location_area(id_: int) -> str:
    """
    Look up location area information.

    Args:
        id_: ID of the location area

    Returns:
        String containing area details and encounter methods.
    """
    try:
        result = loaders.location_area(id_)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching location area: {str(e)}"


def get_pal_park_area(id_or_name: Union[int, str]) -> str:
    """
    Look up Pal Park area information.

    Args:
        id_or_name: ID or name of the Pal Park area

    Returns:
        String containing Pal Park area details.
    """
    try:
        result = loaders.pal_park_area(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching pal park area: {str(e)}"


def get_region(id_or_name: Union[int, str]) -> str:
    """
    Look up region information.

    Args:
        id_or_name: ID or name of the region (e.g., 1 or "kanto")

    Returns:
        String containing region details, locations, and Pokédexes.
    """
    try:
        result = loaders.region(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching region: {str(e)}"


def get_ability(id_or_name: Union[int, str]) -> str:
    """
    Look up ability information.

    Args:
        id_or_name: ID or name of the ability (e.g., 1 or "stench")

    Returns:
        String containing ability details, effects, and Pokémon that have it.
    """
    try:
        result = loaders.ability(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching ability: {str(e)}"


def get_characteristic(id_: int) -> str:
    """
    Look up characteristic information.

    Args:
        id_: ID of the characteristic

    Returns:
        String containing characteristic details and descriptions.
    """
    try:
        result = loaders.characteristic(id_)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching characteristic: {str(e)}"


def get_egg_group(id_or_name: Union[int, str]) -> str:
    """
    Look up egg group information.

    Args:
        id_or_name: ID or name of the egg group (e.g., 1 or "monster")

    Returns:
        String containing egg group details and member species.
    """
    try:
        result = loaders.egg_group(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching egg group: {str(e)}"


def get_gender(id_or_name: Union[int, str]) -> str:
    """
    Look up gender information.

    Args:
        id_or_name: ID or name of the gender (e.g., 1 or "female")

    Returns:
        String containing gender details and associated species.
    """
    try:
        result = loaders.gender(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching gender: {str(e)}"


def get_growth_rate(id_or_name: Union[int, str]) -> str:
    """
    Look up growth rate information.

    Args:
        id_or_name: ID or name of the growth rate (e.g., 1 or "slow")

    Returns:
        String containing growth rate details, level formula, and species.
    """
    try:
        result = loaders.growth_rate(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching growth rate: {str(e)}"


def get_nature(id_or_name: Union[int, str]) -> str:
    """
    Look up nature information.

    Args:
        id_or_name: ID or name of the nature (e.g., 1 or "hardy")

    Returns:
        String containing nature details and stat modifiers.
    """
    try:
        result = loaders.nature(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching nature: {str(e)}"


def get_pokeathlon_stat(id_or_name: Union[int, str]) -> str:
    """
    Look up Pokéathlon stat information.

    Args:
        id_or_name: ID or name of the Pokéathlon stat

    Returns:
        String containing Pokéathlon stat details.
    """
    try:
        result = loaders.pokeathlon_stat(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching pokeathlon stat: {str(e)}"


def get_pokemon(id_or_name: Union[int, str]) -> str:
    """
    Look up Pokémon information.

    Args:
        id_or_name: ID or name of the Pokémon (e.g., 25 or "pikachu")

    Returns:
        String containing Pokémon details including stats, types, abilities,
        moves, sprites, and more.
    """
    try:
        result = loaders.pokemon(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching pokemon: {str(e)}"


def get_pokemon_color(id_or_name: Union[int, str]) -> str:
    """
    Look up Pokémon color information.

    Args:
        id_or_name: ID or name of the color (e.g., 1 or "black")

    Returns:
        String containing color details and species with that color.
    """
    try:
        result = loaders.pokemon_color(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching pokemon color: {str(e)}"


def get_pokemon_form(id_or_name: Union[int, str]) -> str:
    """
    Look up Pokémon form information.

    Args:
        id_or_name: ID or name of the form

    Returns:
        String containing form details and differences.
    """
    try:
        result = loaders.pokemon_form(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching pokemon form: {str(e)}"


def get_pokemon_habitat(id_or_name: Union[int, str]) -> str:
    """
    Look up Pokémon habitat information.

    Args:
        id_or_name: ID or name of the habitat (e.g., 1 or "cave")

    Returns:
        String containing habitat details and species in that habitat.
    """
    try:
        result = loaders.pokemon_habitat(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching pokemon habitat: {str(e)}"


def get_pokemon_shape(id_or_name: Union[int, str]) -> str:
    """
    Look up Pokémon shape information.

    Args:
        id_or_name: ID or name of the shape (e.g., 1 or "ball")

    Returns:
        String containing shape details and species with that shape.
    """
    try:
        result = loaders.pokemon_shape(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching pokemon shape: {str(e)}"


def get_pokemon_species(id_or_name: Union[int, str]) -> str:
    """
    Look up Pokémon species information.

    Args:
        id_or_name: ID or name of the species (e.g., 25 or "pikachu")

    Returns:
        String containing species details including flavor text, evolution chain,
        habitat, and varieties.
    """
    try:
        result = loaders.pokemon_species(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching pokemon species: {str(e)}"


def get_stat(id_or_name: Union[int, str]) -> str:
    """
    Look up stat information.

    Args:
        id_or_name: ID or name of the stat (e.g., 1 or "hp")

    Returns:
        String containing stat details and affecting natures.
    """
    try:
        result = loaders.stat(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching stat: {str(e)}"


def get_type(id_or_name: Union[int, str]) -> str:
    """
    Look up type information.

    Args:
        id_or_name: ID or name of the type (e.g., 1 or "normal")

    Returns:
        String containing type details, damage relations, and Pokémon of that type.
    """
    try:
        result = loaders.type_(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching type: {str(e)}"


def get_language(id_or_name: Union[int, str]) -> str:
    """
    Look up language information.

    Args:
        id_or_name: ID or name of the language (e.g., 1 or "ja")

    Returns:
        String containing language details.
    """
    try:
        result = loaders.language(id_or_name)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching language: {str(e)}"


def get_sprite(sprite_type: str, sprite_id: Union[int, str]) -> str:
    """
    Look up sprite information.

    Args:
        sprite_type: Type of sprite (e.g., "pokemon", "items")
        sprite_id: ID or name of the sprite

    Returns:
        String containing sprite URL or data.
    """
    try:
        result = loaders.sprite(sprite_type, sprite_id)
        return _format_response(result)
    except Exception as e:
        return f"Error fetching sprite: {str(e)}"
