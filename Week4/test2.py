numbers = [1, 2, 3, 4]
result = []

for x in numbers:
    result.append(x * 2)

print(result)  # [2, 4, 6, 8]

ans = list(map(lambda x: x * 2, numbers))

print(ans)  

y = list(filter(lambda x: x % 2 == 0, numbers))
print(y)  # [2, 4]

