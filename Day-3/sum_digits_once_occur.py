n = 1223451
temp = n
total = 0

while temp > 0:
    digit = temp % 10
    count = 0
    check = n

    while check > 0:
        d = check % 10

        if d == digit:
            count += 1

        check //= 10

    if count == 1:
        total += digit

    temp //= 10

print(total)