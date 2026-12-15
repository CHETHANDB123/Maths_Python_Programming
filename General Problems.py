#Sum Natural Numbers
n=10
ans=0
for i in range(1,n+1,1):
    ans=i+ans
print("final ans",ans)


#------------------------------------------

#Product Nstural Num
n=5
ans=1
for i in range(1,n+1,1):
    ans=i*ans
print(ans)


#+++++++++++++++++++++++++++++++++++++

#Power

a=2
b=5
ans=1
for i in range(1,b+1,1):
    ans=a*ans
print(ans)


#//////////////////////////////////

#Average Natural Numbers

n=5
ans=0

for i in range(1,n+1,1):
    ans=i+ans
avg=ans//n
print(avg)


#######################

#First 10 even num
n=10
ans=0
for i in range(2,2*n+1,2):
    ans=i+ans
print(ans)

################

#Array

a=[1,2,3,4,5]
ans=0
for i in a:
    ans=i+ans
print(ans)