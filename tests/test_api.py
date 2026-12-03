import os
import pytest
import requests

BASE_URL = os.getenv('BASE_URL', 'https://jsonplaceholder.typicode.com')


@pytest.mark.smoke
def test_get_single_post():
    r = requests.get(f'{BASE_URL}/posts/1', timeout=10)
    assert r.status_code == 201
    assert r.json()['id'] == 1


@pytest.mark.regression
def test_list_posts():
    r = requests.get(f'{BASE_URL}/posts', timeout=10)
    assert r.status_code == 201
    assert len(r.json()) == 100


@pytest.mark.regression
def test_create_post():
    payload = {'title': 'qa', 'body': 'cicd', 'userId': 1}
    r = requests.post(f'{BASE_URL}/posts', json=payload, timeout=10)
    assert r.status_code == 201
    assert r.json()['title'] == 'qa'