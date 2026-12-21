def power(a, b):
    if b == 0:
        return 1

    return a * power(a, b - 1)

a = 3
b = 4

result = power(a, b)
print(result)