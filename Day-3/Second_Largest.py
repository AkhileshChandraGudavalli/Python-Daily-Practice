n = 58321

largest = 0
sec_largest = 0

for _ in range(5):
    digit = n % 10
    n //= 10

    if digit > largest:
        sec_largest = largest
        largest = digit
    elif digit > sec_largest:
        sec_largest = digit

print(sec_largest)
    
        
    