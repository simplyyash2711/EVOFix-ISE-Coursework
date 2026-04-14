assert is_palindrome("racecar") == True, "Failed on simple lowercase palindrome"
assert is_palindrome("Racecar") == True, "Failed on capitalized palindrome"
assert is_palindrome("A man a plan a canal Panama") == True, "Failed on sentence palindrome with spaces"
assert is_palindrome("hello") == False, "Failed on non-palindrome"
print("All tests passed!")
