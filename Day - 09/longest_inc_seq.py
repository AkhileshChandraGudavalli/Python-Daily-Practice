#Given a list of numbers, find the length of the longest sequence where each number is greater than the previous number.

# input - n = [5, 10, 15, 3, 7, 9, 12, 2]


n = list(map(int,input("enter a list of number : ").split()))

best = 1
current = 1


for i in range(1,len(n)):
    if n[i-1] < n[i]:
        current +=1        
        if current > best:
            best = current
    else:
        current = 1
   
print(best)
        