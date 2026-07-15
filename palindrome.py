n=12345
temp=n
rev=0
while n>0:
    d=n%10
    n//=10
    rev=rev*10+d
if rev==temp:
    print("palindrome")
else:
      print("not palindrome")
