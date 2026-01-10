import requests
import pytest

BASE_URL = 'https://dog.ceo/api'


class TestDogAPI:

    def test_get_all_breeds(self):
        response = requests.get(f'{BASE_URL}/breeds/list/all')
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data["message"], dict)

        assert len(data) > 0

    def test_get_random_dog_image(self):
        response = requests.get(f"{BASE_URL}/breeds/image/random")
        assert response.status_code == 200

        data = response.json()
        assert data["message"].endswith(('.jpg', '.jpeg', '.png')), f"Image {data} is not in the correct format"

    @pytest.mark.parametrize("breed", ["labrador", "retriever"])
    def test_get_breed_images(self, breed):
        response = requests.get(f"{BASE_URL}/breed/{breed}/images")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data["message"], list)

        assert len(data["message"]) > 0, f"Empty list for breed: {breed}"

        for image_url in data["message"]:
            assert f"/breeds/{breed}" in image_url, f"Image {image_url} does not match the breed {breed}"
            assert image_url.endswith(('.jpg', '.jpeg', '.png')), f"Image {image_url} is not in the correct format"

    @pytest.mark.parametrize("breed, sub_breed", [
        ("hound", "afghan"),
        ("hound", "basset")
    ])
    def test_get_sub_breed_images(self, breed, sub_breed):
        response = requests.get(f"{BASE_URL}/breed/{breed}/{sub_breed}/images")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data["message"], list)

        assert len(data["message"]) > 0, f"Empty image list for subbreed {sub_breed} of breed {breed}"

        for image_url in data["message"]:
            assert f"{breed}" in image_url.lower(), f"Image {image_url} does not contain breed {breed}"
            assert f"{sub_breed}" in image_url.lower(), f"Image {image_url} does not contain subbreed {sub_breed}"
            assert image_url.endswith(('.jpg', '.jpeg', '.png')), f"Image {image_url} is not in the correct format"

    @pytest.mark.parametrize("breed", ["labrador", "retriever"])
    def test_get_random_breed_images(self, breed):
        response = requests.get(f"{BASE_URL}/breed/{breed}/images/random")
        assert response.status_code == 200

        data = response.json()

        image_url = data["message"]
        assert f"/breeds/{breed}" in image_url, f"Image {image_url} does not match the breed {breed}"
        assert image_url.endswith(('.jpg', '.jpeg', '.png')), f"Image {image_url} is not in the correct format"

