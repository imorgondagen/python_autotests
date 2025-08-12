import requests
import pytest

URL = 'https://api.pokemonbattle.ru/v2'
TOKEN = '0570eb8d4481e1deb31b007e318796c2'
HEADER = {'Content-Type' : 'application/json', 'trainer_token' : TOKEN}
TRAINER_ID = '37797'

def test_trainers_200():
    response = requests.get(url = f'{URL}/pokemons', params = {'trainer_id' : TRAINER_ID})
    assert response.status_code == 200

def test_trainer_name():
    response_get = requests.get(url = f'{URL}/trainers', params = {'trainer_id' : TRAINER_ID})
    assert response_get.json()["data"][0]['trainer_name'] == 'Morgondagen'

@pytest.mark.parametrize ('key, value', [('trainer_name', 'Morgondagen'), ('id' f'{TRAINER_ID}')])
def test_parametrize (key, value):
    response_parametrize = requests.get(url = f'{URL}/trainers', params = {'trainer_id' : TRAINER_ID})
    assert response_parametrize.json()["data"][0][key] == value