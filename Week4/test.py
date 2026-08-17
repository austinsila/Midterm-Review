def add(x, y):
    return x + y

result = add(5, 3)
print(result)

plus = lambda x, y: x + y
ans = plus(5, 3)
print(ans)

numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(squared)