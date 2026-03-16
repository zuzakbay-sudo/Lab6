n = int(input().strip())
words = input().split()
longest = max(words, key=len)
print(longest)