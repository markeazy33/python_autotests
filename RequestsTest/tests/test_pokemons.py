import requests

BASE_URL = "https://api.pokemonbattle.ru/v2"
TRAINER_TOKEN = "f07ef424c5ef4e515e0af290c5138997"
TRAINER_ID = "63551"  

HEADERS = {
    "Content-Type": "application/json",
    "trainer_token": TRAINER_TOKEN
}


def test_trainer_info_status_code():
    """
    Проверяет, что запрос информации о тренере возвращает статус 200.
    """
    response = requests.get(
        url=f"{BASE_URL}/trainers/{TRAINER_ID}",
        headers=HEADERS
    )

    assert response.status_code == 200, (
        f"Ожидался статус 200, а получили {response.status_code}"
    )


def test_trainer_name_in_response():
    """
    Проверяет, что в ответе есть поле trainer_name с именем тренера.
    """
    response = requests.get(
        url=f"{BASE_URL}/trainers/{TRAINER_ID}",
        headers=HEADERS
    )

    data = response.json()

    assert "trainer_name" in data, "В ответе нет поля trainer_name"
    assert data["trainer_name"] != "", "Имя тренера пустое"