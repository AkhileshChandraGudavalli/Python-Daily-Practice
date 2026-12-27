#Given a list of numbers, find how many elements are greater than the average of the list.

numbers = list(map(int,input("Enter numbers : ").split()))

avg  = 0
count = 0
add = 0

for i in range(len(numbers)):
    add = add + numbers[i]
    
avg = add / len(numbers)

for j in numbers:
    if j>avg:
        count +=1
        
print(count)