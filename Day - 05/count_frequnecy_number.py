#Given a list and a target number, count how many times the target appears.

#List: 10 20 10 30 10 40 20
#Target: 10
#Output: 3

numbers = list(map(int,input("Enter list of numbers : ").split()))
target = int(input("Enter a target number  to count : "))
count = 0

for i in numbers:
    if i==target:
        count += 1
print("Count of Targeted number : ",count)
