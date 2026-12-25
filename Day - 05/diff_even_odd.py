#Find the difference between sum of even and odd numbers

#Sum of even numbers − Sum of odd numbers

n = list(map(int,input("Enter a list of numbers :").split()))

even_total = 0
odd_total = 0

for i in range(len(n)):
    if n[i] % 2 == 0:
        even_total += n[i]
    else:
        odd_total +=n[i]
        
print("Difference B/W Sum of even numbers − Sum of odd numbers : ",even_total - odd_total)