import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


class TestJSONPlaceholderAPI:

    def test_get_all_posts(self):
        response = requests.get(f"{BASE_URL}/posts")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 100

    def test_get_single_post(self):
        response = requests.get(f"{BASE_URL}/posts/1")
        assert response.status_code == 200

        data = response.json()
        assert data["id"] == 1
        assert "title" in data
        assert "body" in data
        assert "userId" in data

    @pytest.mark.parametrize("user_id", [1, 2])
    def test_get_posts_by_user(self, user_id):
        response = requests.get(f"{BASE_URL}/posts?userId={user_id}")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data, list)
        for post in data:
            assert post["userId"] == user_id

    @pytest.mark.parametrize("post_id", [1, 10])
    def test_get_comments_for_post(self, post_id):
        response = requests.get(f"{BASE_URL}/posts/{post_id}/comments")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data, list)
        for comment in data:
            assert comment["postId"] == post_id

    def test_create_post(self):
        new_post = {
            "title": "Test Post",
            "body": "This is a test post",
            "userId": 1
        }

        response = requests.post(f"{BASE_URL}/posts", json=new_post)
        assert response.status_code == 201

        data = response.json()
        assert data["title"] == new_post["title"]
        assert data["body"] == new_post["body"]
        assert data["userId"] == new_post["userId"]
        assert "id" in data

    def test_update_post(self):
        updated_post = {
            "id": 1,
            "title": "Updated Title",
            "body": "This is a test post",
            "userId": 1
        }

        response = requests.put(f"{BASE_URL}/posts/1", json=updated_post)
        assert response.status_code == 200

        data = response.json()
        assert data["title"] == updated_post["title"]
        assert data["body"] == updated_post["body"]
