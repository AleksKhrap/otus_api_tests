import pytest
import requests

BASE_URL = "https://api.openbrewerydb.org/v1/breweries"


class TestBreweryAPI:

    def test_search_breweries(self):
        response = requests.get(f"{BASE_URL}?query=brew")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data, list)

    @pytest.mark.parametrize("brewery_count", [2, 5])
    def test_get_brewery_by_id(self, brewery_count):
        response = requests.get(f"{BASE_URL}?per_page={brewery_count}")
        assert response.status_code == 200

        breweries = response.json()
        assert len(breweries) == brewery_count

    @pytest.mark.parametrize("city", ["san_diego", "los_angeles", "detroit"])
    def test_get_breweries_by_city(self, city):
        response = requests.get(f"{BASE_URL}?by_city={city}")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data, list)

    @pytest.mark.parametrize("brewery_type", ["regional", "brewpub"])
    def test_get_breweries_by_type(self, brewery_type):
        response = requests.get(f"{BASE_URL}?by_type={brewery_type}")
        assert response.status_code == 200

        data = response.json()
        if data:
            assert data[0]["brewery_type"] == brewery_type

    def test_get_random_brewery(self):
        response = requests.get(f"{BASE_URL}/random")
        assert response.status_code == 200

        data = response.json()
        assert len(data) == 1
