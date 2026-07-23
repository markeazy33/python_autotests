# Pokemon Battle API Tests

Автотесты для REST API битвы покемонов на Python + pytest.

## Что тестируем

API: https://api.pokemonbattle.ru


## Как запустить

1. Установи зависимости:
```
pip install -r requirements.txt
```
2. Создай .env:
```
TRAINER_TOKEN=твой_токен
TRAINER_ID=твой_id
```
3. Выполни запросы:
```
python main.py
```
4. Запусти тесты:
```
pytest tests/ -v
```