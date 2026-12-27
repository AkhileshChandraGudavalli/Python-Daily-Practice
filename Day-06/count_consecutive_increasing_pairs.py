#Given a list, count how many times a number is followed by a larger number.

#  l = [10,20,15,25,30,12]

''' 10 → 20 (increasing)
    15 → 25 (increasing)
    25 → 30 (increasing) '''
    
    
n = list(map(int,input("Enter integers : ").split()))

count = 0
for i in range(len(n)-1):
    if n[i] < n[i+1]:
        count += 1
print("Count of consecutive increasing number : ",count)