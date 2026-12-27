#Given a list of integers, find both the largest and smallest numbers.

numbers = list(map(int,input("Enter a integers : ").split()))

smallest = numbers[0]
largest = numbers[0] 

for i in numbers:
    if i>largest:
        largest =i
        
    elif i<smallest:
        smallest = i

print("Smallest number : ",smallest)
print("Largest nummber : ",largest)