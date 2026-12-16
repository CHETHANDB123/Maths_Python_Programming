#Take a number and Destroy the number using 

num=3721
copy=num
rev=0
while(num!=0):
    r=num%10
    num=num//10
    rev=rev*10
    rev=rev+r
num=copy
print(rev)
print(copy)
print(num)