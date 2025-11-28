import requests

class TestURLStatus:
    def test_url_status(self, url, status_code):
        response = requests.get(url)
        assert response.status_code == status_code, (
            f"Expected {status_code}, but received {response.status_code} for URL: {url}"
        )
