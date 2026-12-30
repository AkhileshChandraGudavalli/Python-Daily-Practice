#Given a list, count how many times the direction changes from decreasing to increasing or increasing to decreasing.

# input - n = [50, 40, 30, 35, 45, 20, 10, 15]

n = list(map(int,input("enter a number :").split()))

previous = ""
count = 0

for i in range(1,len(n)):
    if n[i-1] > n[i]:
        current = "decreasing"
    else:
        current = "increasing"
        
    if previous != "" and previous != current:
        count += 1
    previous = current
print(count)