def is_palindrome(n, original=None):
    if original is None:
        original = n

    if n == 0:
        return original == 0

    return is_palindrome(n // 10, original)
