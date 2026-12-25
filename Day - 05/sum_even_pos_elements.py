#Given a list, calculate the sum of elements at even indices (0, 2, 4, 6...).

n = list(map(int,input("Enter a list of numbers : ").split()))

total=0

for i in range(len(n)):
    if i % 2 == 0:
        total  += n[i]
        
print("Sum of even indices : ",total)