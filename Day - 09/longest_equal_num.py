# longest consecutive numbers

# input - [2,2,2,3,3,3,9,9,9,9,8]


n = list(map(int,input("enter a list of number : ").split()))

best = 1
current = 1

for i in range(1,len(n)):
    if n[i-1] == n[i]:
        current +=1        
        if current > best:
            best = current
    else:
        current = 1
   
print("longest equal numbers : ",best)
        