#Given a list of integers, find the length of the longest consecutive sequence where even and odd numbers alternate.

#input  - n = [2, 5, 8, 7, 10, 12, 3, 6]
#output - 5 

n = list(map(int,input("enter a even and odd list of nums : ").split()))

best = 1
previous = ""
current = 1

for i in range(len(n)):
    if n[i] % 2 == 0:
        parity = "even"
    else:
        parity = "odd"
        
   
    if previous != "" and previous != parity:
        current +=1
    else:
        current = 1
    
        
    if current > best:
        best = current
    previous = parity
print(best)