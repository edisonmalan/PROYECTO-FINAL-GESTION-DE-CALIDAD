import requests
from pokemons.models import Pokemon, Ability, Sprites

API_URL = 'https://pokeapi.co/api/v2/pokemon'

def get_pokemons(offset=0, limit=20):
    response = requests.get(f"{API_URL}?offset={offset}&limit={limit}")
    return response.json()["results"]

def get_pokemon(name):
    response = requests.get(f"{API_URL}/{name}")
    return response.json()

def load_pokemons():
    Pokemon.objects.all().delete()
    pokemons_count = 1302
    limit = 40
    for offset in range(0, pokemons_count, limit):
        print(f"Cargando pokemons de {offset} a {offset + limit}")
        pokemons_api_response = get_pokemons(offset, limit)
        for pokemon_api in pokemons_api_response:
            pokemon_info = get_pokemon(pokemon_api["name"])
            print(f"Cargando pokemon {pokemon_api['name']}")
            pokemon = Pokemon.objects.create(
                id=pokemon_info["id"],
                name=pokemon_info["name"],
                url=pokemon_api["url"],
                height=pokemon_info["height"],
                weight=pokemon_info["weight"],
                sprites=Sprites.objects.create(
                    front_default=pokemon_info["sprites"].get("front_default", None),
                    back_default=pokemon_info["sprites"].get("back_default", None),
                    front_shiny=pokemon_info["sprites"].get("front_shiny", None),
                    back_shiny=pokemon_info["sprites"].get("back_shiny", None),
                    front_defaut_female=pokemon_info["sprites"].get("front_defaut_female", None),
                    back_default_female=pokemon_info["sprites"].get("back_default_female", None),
                    front_shiny_female=pokemon_info["sprites"].get("front_shiny_female", None),
                    back_shiny_female=pokemon_info["sprites"].get("back_shiny_female", None),
                )
            )
            for ability_api in pokemon_info["abilities"]:
                Ability.objects.create(
                    name=ability_api["ability"]["name"],
                    url=ability_api["ability"]["url"],
                    pokemon=pokemon
                )

        print(f"Cargados {Pokemon.objects.count() } pokemons")