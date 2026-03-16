s = input().strip()
vowels = "aeiouAEIOU"
has_vowel = any(ch in vowels for ch in s)
print("Yes" if has_vowel else "No")