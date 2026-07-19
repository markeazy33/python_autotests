import pytest
import requests

BASE_URL = "https://api.pokemonbattle.ru/v2"
TRAINER_TOKEN = "f07ef424c5ef4e515e0af290c5138997"
TRAINER_ID = "63551"  

HEADERS = {
    "Content-Type": "application/json",
    "trainer_token": TRAINER_TOKEN
}


@pytest.fixture
def trainer_response():
    """
    Фикстура делает запрос к API и возвращает ответ.
    Выполняется заново для каждого теста — данные всегда актуальные.
    """
    return requests.get(
        url=f"{BASE_URL}/trainers/{TRAINER_ID}",
        headers=HEADERS
    )


@pytest.fixture
def trainer_data(trainer_response):
    """
    Фикстура берёт ответ от trainer_response и возвращает распарсенный JSON.
    Зависит от trainer_response — pytest сам вызовет их в правильном порядке.
    """
    return trainer_response.json()


def test_status_code_200(trainer_response):
    """
    Проверяем, что сервер возвращает статус 200.
    Используем фикстуру trainer_response — не дублируем код запроса.
    """
    assert trainer_response.status_code == 200, (
        f"Ожидался статус 200, получен {trainer_response.status_code}"
    )


def test_trainer_name_exists(trainer_data):
    """
    Проверяем, что в ответе есть имя тренера.
    Фикстура trainer_data уже содержит готовый словарь.
    """
    assert "trainer_name" in trainer_data, "Поле trainer_name отсутствует в ответе"


def test_trainer_name_not_empty(trainer_data):
    """
    Проверяем, что имя тренера не пустое.
    """
    assert trainer_data["trainer_name"] != "", "Имя тренера не должно быть пустым"


def test_trainer_id_matches(trainer_data):
    """
    Проверяем, что ID в ответе совпадает с запрошенным.
    """
    assert trainer_data["id"] == TRAINER_ID, (
        f"Ожидался ID {TRAINER_ID}, получен {trainer_data['id']}"
    )


def test_response_has_required_fields(trainer_data):
    """
    Проверяем наличие всех обязательных полей из документации.
    Параметризовать не стал — проверяем одним assert для читаемости.
    """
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
    """
    Проверяем структуру покемонов в покеболах.
    Если покеболы пустые — тест всё равно пройдёт.
    """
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