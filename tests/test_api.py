import pytest
from playwright.sync_api import APIRequestContext, Playwright

from utils.config import Config


@pytest.fixture(scope="session")
def api_context(playwright: Playwright) -> APIRequestContext:
    context = playwright.request.new_context(base_url=Config.API_BASE_URL)
    yield context
    context.dispose()


@pytest.mark.api
@pytest.mark.smoke
def test_get_users(api_context: APIRequestContext):
    response = api_context.get("/users")
    assert response.status == 200
    users = response.json()
    assert len(users) > 0
    assert "email" in users[0]


@pytest.mark.api
def test_create_post(api_context: APIRequestContext):
    response = api_context.post(
        "/posts",
        data={"title": "Playwright API Test", "body": "Created via Playwright", "userId": 1},
    )
    assert response.status == 201
    assert response.json()["title"] == "Playwright API Test"
