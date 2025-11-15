n=int(input("Enter"))
a=0
b=1
if n!=0:
    print(a)
if n!=1 and n!=0:
    print(b)
sum=0
i=3
while i<=n:
    sum=a+b
    a,b=b,sum
    print(sum)
    i=i+1