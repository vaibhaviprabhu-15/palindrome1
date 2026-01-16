from palindrome import is_palindrome

# Test Case 1: Simple palindrome word
def test_palindrome_word():
    assert is_palindrome("madam") == True


# Test Case 2: Not a palindrome
def test_not_palindrome():
    assert is_palindrome("hello") == False


# Test Case 3: Single character (always palindrome)
def test_single_character():
    assert is_palindrome("a") == True