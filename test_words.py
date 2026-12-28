from words import is_palindrome

def test_simple():
    assert is_palindrome("madam")

def test_not_palindrome():
    assert not is_palindrome("hello")
