#Given a list, find the maximum number of times the same number appears continuously.
#input - numbers = [1, 1, 2, 2, 2, 3, 3, 1]
#output - 3

n = list(map(int,input("Enter a numbers : ").split()))

current = 1
longest = 1

for i in range(1,len(n)):
    if n[i-1] == n[i]:
        current += 1
        if current > longest:
            longest =  current
    else:
        current = 1
        
print(longest)