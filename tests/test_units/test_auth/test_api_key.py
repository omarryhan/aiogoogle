from aiogoogle.auth.managers import ApiKeyManager
from aiogoogle.models import Request
import pytest


@pytest.fixture
def manager():
    return ApiKeyManager()


@pytest.fixture
def key1():
    return "asdasdasidajosnoqwndoasfnwuiefn"


@pytest.fixture
def key2():
    return "asjdaosdniaurn3uh2873he9has9dhASDQ(Dasd"


def test_google_api_is_functional(manager, create_api, key1):
    api = create_api("youtube", "v3")
    request_with_key = api.search.list(part="snippet", q="aiogoogle", key=key1)
    assert key1 in request_with_key.url


# --- tests begin here


def test_doesnt_add_key_when_existing(manager, create_api, key1):
    api = create_api("youtube", "v3")
    request_with_key = api.search.list(part="snippet", q="aiogoogle", key=key1)
    new_request = manager.authorize(request_with_key, key1)
    assert request_with_key.url == new_request.url


def test_adds_key_to_url_with_query(manager, create_api, key1):
    api = create_api("youtube", "v3")
    request_with_key = api.search.list(
        part="snippet", q="aiogoogle", key=key1
    )  # key must be last so that it matches the URL built by authorize()
    request_without_key = api.search.list(part="snippet", q="aiogoogle")
    request_without_key_authorized = manager.authorize(request_without_key, key1)
    assert request_without_key_authorized.url == request_with_key.url


def test_adds_key_to_url_without_query(manager, key1):
    url = "https://example.com/api"
    req = Request(url=url)
    request_with_key = manager.authorize(req, key1)
    assert request_with_key.url == url + "?key=" + key1


def test_adds_key_to_url_without_query_and_with_slash(manager, key1):
    url = "https://example.com/api/"
    req = Request(url=url)
    request_with_key = manager.authorize(req, key1)
    assert request_with_key.url == url[:-1] + "?key=" + key1
