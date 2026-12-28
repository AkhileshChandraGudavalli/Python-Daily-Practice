#Given a list, count how many elements are greater than both their previous and next elements.

#input - numbers = [10, 25, 15, 30, 20, 5]
#output - 2 

n = list(map(int,input("Enter a numbers : ").split()))

count = 0

for i in range(1,len(n)-1):
    if n[i] > n[i+1] and n[i] > n[i-1]:
        count +=1
        
print("Count numbers greater than their neighbors : ",count)