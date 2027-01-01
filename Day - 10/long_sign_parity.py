#Given a list of integers, find the length of the longest consecutive sequence where all numbers have the same sign.

# input - n = [2, 5, 0, -3, -7, -8, 4]
# output - 3

n = list(map(int,input("enter a even and odd list of nums : ").split()))

best = 1
previous = ""
current = 1

for i in range(len(n)):
    if n[i] > 0:
        parity = "positive"
    elif n[i] < 0:
        parity = "negative"
    else :
        parity = "zero"
        
   
    if previous != "" and previous == parity:
        current +=1
    else:
        current = 1
    
        
    if current > best:
        best = current
    previous = parity
    
print(best)