num=145
copy=num
ans=0

while(num!=0):
    r=num%10
    num=num//10

    fact=1
    for i in range(1,r+1,1):
        fact=fact*i
    ans=ans+fact
num=copy
if(ans==num):
    print("Strong")
else:
    print("Not a Strong")