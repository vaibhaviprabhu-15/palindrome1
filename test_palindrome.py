from palindrome import palindrome

def test_palindrome_true_1(capsys):
    palindrome("madam")
    captured = capsys.readouterr()
    assert captured.out.strip() == "Palindrome"

def test_palindrome_false(capsys):
    palindrome("hello")
    captured = capsys.readouterr()
    assert captured.out.strip() == "Not Palindrome"

def test_palindrome_true_2(capsys):
    palindrome("racecar")
    captured = capsys.readouterr()
    assert captured.out.strip() == "Palindrome"
