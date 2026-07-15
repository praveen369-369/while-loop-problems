n=12345
rev=0
while n>0:
    d=n%10
    n//=10
    rev=rev*10+d
print(rev)