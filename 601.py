n = int(input().strip())
numbers = list(map(int, input().split()))
result = sum(map(lambda x: x * x, numbers))
print(result)