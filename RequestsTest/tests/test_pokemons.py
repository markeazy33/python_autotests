import pytest
import requests
from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = "https://api.pokemonbattle.ru/v2"
TRAINER_TOKEN = os.getenv("TRAINER_TOKEN")
TRAINER_ID = os.getenv("TRAINER_ID")

HEADERS = {
    "Content-Type": "application/json",
    "trainer_token": TRAINER_TOKEN
}


@pytest.fixture
def trainer_response():
    return requests.get(
        url=f"{BASE_URL}/trainers/{TRAINER_ID}",
        headers=HEADERS
    )


@pytest.fixture
def trainer_data(trainer_response):
    return trainer_response.json()


def test_status_code_200(trainer_response):
    assert trainer_response.status_code == 200, (
        f"Ожидался статус 200, получен {trainer_response.status_code}"
    )


def test_trainer_name_exists(trainer_data):
    assert "trainer_name" in trainer_data, "Поле trainer_name отсутствует в ответе"


def test_trainer_name_not_empty(trainer_data):
    assert trainer_data["trainer_name"] != "", "Имя тренера не должно быть пустым"


def test_trainer_id_matches(trainer_data):
    assert trainer_data["id"] == TRAINER_ID, (
        f"Ожидался ID {TRAINER_ID}, получен {trainer_data['id']}"
    )


def test_response_has_required_fields(trainer_data):
    required_fields = [
        "id", "trainer_name", "level", "pokemons",
        "pokemons_in_pokeballs", "is_premium",
        "premium_duration", "avatar_id", "city"
    ]
    for field in required_fields:
        assert field in trainer_data, (
            f"Обязательное поле '{field}' отсутствует в ответе"
        )


def test_pokemons_in_pokeballs_structure(trainer_data):
    pokeballs = trainer_data["pokemons_in_pokeballs"]
    if pokeballs:
        required_pokemon_fields = [
            "id", "name", "stage", "photo_id",
            "attack", "trainer_id", "status", "in_pokeball"
        ]
        for pokemon in pokeballs:
            for field in required_pokemon_fields:
                assert field in pokemon, (
                    f"У покемона {pokemon.get('id', '?')} нет поля '{field}'"
                )