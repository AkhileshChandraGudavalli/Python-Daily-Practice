#Longest Consecutive Decreasing Sequence

# input - n = [50, 40, 30, 35, 25, 20, 15, 10]


n = list(map(int,input("enter a list of number : ").split()))

best = 1
current = 1


for i in range(1,len(n)):
    if n[i-1] > n[i]:
        current +=1        
        if current > best:
            best = current
    else:
        current = 1
   
print("longest decresing elements : " ,best)
        