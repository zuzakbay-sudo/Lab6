n = int(input().strip())
numbers = list(map(int, input().split()))
count = sum(map(bool, numbers))
print(count)