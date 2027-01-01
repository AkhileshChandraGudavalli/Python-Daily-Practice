#Given a list, find the longest consecutive sequence where the difference between adjacent elements is strictly increasing.

# input - n = [1, 2, 4, 7, 11, 3, 5, 8]
# output - 5

n = list(map(int,input("enter numbers : ").split()))

previous_diff = n[1] - n[0]
best = 2
current = 2

for i in range(2,len(n)):
    
    diff = n[i] - n[i-1]
        
    
    if diff > previous_diff:
        current +=1
    else:
        current = 2
        
    if current > best:
        best = current
    previous_diff = diff
    
print(best)
        