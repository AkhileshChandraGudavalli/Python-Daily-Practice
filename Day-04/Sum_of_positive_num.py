#Sum of Positive Numbers
#list=[10,-2,-4,20,16,-1]     output : 36


numbers = list(map(int,input("enter integers :").split()))

result = 0

for i in numbers :
    if i > 0 :
        result +=i
print(result)