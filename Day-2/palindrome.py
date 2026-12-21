def palindrome(n):
    
    if len(n)<=1:
       return True
   
    if n[0] != n[-1]:
        return False
    return palindrome(n[1:-1])
s = input("Enter a string").lower()
res = palindrome(s)

if res:
    print("Palindrome")
else:
      print("not Palindrome")