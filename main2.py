n=int(input("enter the number:"))
sum=0
temp=n
while temp>0:
    digit=10%temp
    sum+=digit**3
temp//=10
if n==sum:
    print(n,"is a armstrong number")
else:
    print(n,"is not a armstrong number")