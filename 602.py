n = int(input().strip())
numbers = list(map(int, input().split()))
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(len(evens))