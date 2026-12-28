#Given a list, find the length of the longest continuous sequence where each number is greater than the previous number.
#input - numbers = [1, 2, 3, 2, 4, 5, 6, 1]
#output - 4 

n = list(map(int,input("enter a list of numbers : ").split()))


longest = 1
current = 1

for i in range(1,len(n)):
    if n[i] > n[i-1]:
        current += 1
        if current > longest:
            longest = current
    else:
        current = 1
        
print("longest increasing count  : ",longest)