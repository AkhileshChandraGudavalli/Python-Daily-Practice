# Find largest number 


numbers = list(map(int,input("Enter a numbers : ").split()))

largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i 
print ("Largest Number : " , largest)