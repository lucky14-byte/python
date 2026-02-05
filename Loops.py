# while loop
"""i= 1  #iterator
while i<=10: #condition
    print("lucky",i)
    i+=1 #increment

#print number from 1 to 5
i=1
while i<=5:
    print(i)
    i+=1 
    print("loop ended")

# print number from 5 to 1 #reverse order
i=5
while i>=1:
    print(i)
    i-=1

#practice question of while loop
#question 1

#print number 1 to 100
i=1
while i<=100:
    print(i)
    i+=1
#reverse order
i=100
while i>=1:
    print(i)
    i-=1
   #question 2
   
# print table of user input
n=int(input("enter the number : "))
i =1
while i<=10:
    print(n*i)
    i+=1

    #question 3
    #print list

    
nums = [1,4,9,16,25,36,49,64,81,100]
idx =0
while idx<len(nums):
    print(nums[idx])
    idx +=1

#question 4
#search for a number x in this tuple using loop:
nums = (1,4,9,16,25,36,49,64,81,100)
x =16 #int(input("enter the number to be searched : "))
i = 0
while i<len(nums):
    if(nums[i]==x):
        print("found at index : ",i)
        break
    else:
        print("finding...")
    i +=1

#continue statement 
i=0
while i<=5:
    if(i==4):
        i+=1
        continue
    print(i)
    i+=1
list = [1,2,3,4,5]
for val in list:
    if(val==3):
        continue
    print(val)

#question 5
#print the elements of the following list using a loop:
list =[1,4,9,16,25,36,49,64,81,100]
for val in list:
    print(val)"""

#question 6
#search for a number x in this tuple using loop:
#linear search
tup =(1,4,9,16,25,36,49,64,81,100)
x =16
for val in tup:
    if(val == x):
        print("found")
        continue
    print(val)


 
        
       