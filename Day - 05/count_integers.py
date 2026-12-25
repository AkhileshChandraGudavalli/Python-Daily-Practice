#Given a list, count how many positive numbers, negative numbers and zeros it contains.

n = list(map(int,input("Enter interger values : ").split()))

p_count = 0
n_count = 0
zero_count = 0


for i in range(len(n)):
    if n[i] > 0:
        p_count += 1
    elif n[i] < 0:
        n_count += 1
    else:
        zero_count += 1
        
print("Negative's : ",n_count)    
print("Positive's : ",p_count)
print("Zero's     : ",zero_count)