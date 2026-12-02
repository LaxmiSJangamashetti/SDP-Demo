from app import app, is_palindrome


def test_home():
    r = app.test_client().get("/")
    assert r.status_code == 200


def test_is_palindrome():
    assert is_palindrome("racecar")
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("palindrome")
    assert not is_palindrome(None)


def test_palindrome_endpoint():
    client = app.test_client()

    response = client.get("/palindrome?text=No lemon, no melon")

    assert response.status_code == 200
    assert response.get_json() == {
        "text": "No lemon, no melon",
        "palindrome": True,
    }