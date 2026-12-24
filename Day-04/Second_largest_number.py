#Input: 12 45 7 89 45 56
#Output: 56

numbers = list(map(int,input("Enter numbers : ").split()))

largest = 0
secound_largest = 0

for i in numbers:
    if i > largest:
        secound_largest = largest
        largest = i
    elif i < largest and i > secound_largest:
        secound_largest = i
print("Second Largest Number : ",secound_largest)