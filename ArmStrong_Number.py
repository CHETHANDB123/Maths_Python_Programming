num=371
copy=num
lenght=0
while num!=0:
    r=num%10
    num=num//10
    lenght=lenght+1

num=copy
ans=0
while num!=0:
    r=num%10
    num=num//10
    ans=ans+(r**lenght)
num=copy
if(ans==num):
    print("ArmStrong")
else:
    print("Not ArmStrong")