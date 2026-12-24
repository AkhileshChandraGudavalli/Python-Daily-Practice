# Count even or odd numbers 
# given - [10,12,15,23,9,4]

n = list(map(int,input("Enter list of Numbers : ").split()))

even_count = 0
odd_count = 0

for i in n:
    if i % 2 == 0 :
        even_count += 1
    else:
        odd_count +=1
        
print("Even count : ", even_count)
print("Odd count : ",odd_count)