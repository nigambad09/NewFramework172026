import pytest, requests

@pytest.mark.api
def test_get_post():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    r = requests.get(url)
    assert r.status_code == 200
    assert "userId" in r.text
