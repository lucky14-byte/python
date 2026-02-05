#print(range(5))
#but we have to print number in seqence
"""seq = range(5)

for i in range(5): #range stop 
    print(i)

for i in range(2,5): #range start,stop
    print(i)

for i in range(2,5,1): #range start,stop,step
    print(i)

    #even number
for i in range(2,100,2): 
    print(i)

for i in range(1,101):
    print(i)

for i in range(100,0,-1):
  print(i)

#table 
n = int(input("enter the number : "))
for i in range(1,11):
    print(n*i)

#pass statement

for i in range(5):
    pass
print("some use ful work")


# print the sum of first n number 

n=int(input("enter the first n number : "))
sum = 0
for i in range(1,n+1):
 sum += i
 print("sum of total no. : ",sum)
 
#by while loop

 n =3
  sum=0
 i = 1
  while i<=n:
    sum += i
    i +=1
    print("total no : ",sum)"""

#factorial

n =int(input("enter the number : "))
i =1
fact =1
for i in range(1,n+1):
    fact*=i
    i+=1
    print("factorial is : ", fact)


