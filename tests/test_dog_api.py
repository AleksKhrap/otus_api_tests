import requests
import pytest

BASE_URL = 'https://dog.ceo/api'


class TestDogAPI:

    def test_get_all_breeds(self):
        response = requests.get(f'{BASE_URL}/breeds/list/all')
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data["message"], dict)

    def test_get_random_dog_image(self):
        response = requests.get(f"{BASE_URL}/breeds/image/random")
        assert response.status_code == 200

        data = response.json()
        assert data["message"].endswith(('.jpg', '.jpeg', '.png'))

    @pytest.mark.parametrize("breed", ["labrador", "retriever"])
    def test_get_breed_images(self, breed):
        response = requests.get(f"{BASE_URL}/breed/{breed}/images")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data["message"], list)

    @pytest.mark.parametrize("breed, sub_breed", [
        ("hound", "afghan"),
        ("hound", "basset")
    ])
    def test_get_sub_breed_images(self, breed, sub_breed):
        response = requests.get(f"{BASE_URL}/breed/{breed}/{sub_breed}/images")
        assert response.status_code == 200

    @pytest.mark.parametrize("breed", ["labrador", "retriever"])
    def test_get_random_breed_images(self, breed):
        response = requests.get(f"{BASE_URL}/breed/{breed}/images/random")
        assert response.status_code == 200
