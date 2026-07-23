import requests
from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = "https://api.pokemonbattle.ru/v2"
TRAINER_TOKEN = os.getenv("TRAINER_TOKEN")

HEADERS = {
    "Content-Type": "application/json",
    "trainer_token": TRAINER_TOKEN
}

print("ЗАПРОС №1: Создание покемона")

response_create = requests.post(
    url=f"{BASE_URL}/pokemons",
    json={"name": "generate", "photo_id": -1},
    headers=HEADERS
)

print(f"Статус ответа: {response_create.status_code}")
print(f"Тело ответа: {response_create.json()}")

pokemon_id = response_create.json()["id"]
print(f"Создан покемон с ID: {pokemon_id}")

print("ЗАПРОС №2: Изменение имени покемона")

response_change = requests.put(
    url=f"{BASE_URL}/pokemons",
    json={"pokemon_id": pokemon_id, "name": "generate", "photo_id": -1},
    headers=HEADERS
)

print(f"Статус ответа: {response_change.status_code}")
print(f"Тело ответа: {response_change.json()}")

print("ЗАПРОС №3: Поимка покемона в покебол")

response_pokeball = requests.post(
    url=f"{BASE_URL}/trainers/add_pokeball",
    json={"pokemon_id": pokemon_id},
    headers=HEADERS
)

print(f"Статус ответа: {response_pokeball.status_code}")
print(f"Тело ответа: {response_pokeball.json()}")

print("ВСЕ ЗАПРОСЫ ВЫПОЛНЕНЫ УСПЕШНО!")