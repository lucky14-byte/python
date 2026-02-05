
age= int(input("enter your current age = "))
if (age >= 18):
   print("egligible for voting")
elif  (age<18): 
    print("you are underage")
else:
   print("you are not egligible for voting")
    
# example of cleverif ternary operator
age=int(input("enter your current age : "))
print("yes"or"no") [age>=18]

# another example of ternary operator
salary=float(input("enter the salary"))
tax=salary*(0.1,0.2 ) [salary<=5000]
print(tax)

#type conversion

a = 2
b=3.67
sum=a+b
print(sum) #this can give ans without any error 5.67
#if we have to do a sum of two int  one of them a int is  the string type so there we use type casting

a=int ("2")
b=3.5
print(type(a))
sum=a+b
print(sum)


#input type
name=input("enter your name " )
print( "welcome",name)


#input only give string value but we can change with type casting

value=int(input("enter your age"))
print(type(value))
print(value)

#there is no change happen when we use int befor input but in input this is only string type 

name=input("enter your name ")
age=int( input("enter your age "))
cgpa=float(input("enter your current cgpa "))
print("welcome",name)
print("your age is ",age)
print("your current cgpa is ",cgpa)

#practice question

a= int(input("enter first digit"))
b=int(input("enter second digit"))
sum=a+b
print(sum)

#WAP on input side and print area

a=int(input("enter the side of a square"))
area=a*a
print("area of square is : ",area)

#INPUT TWO NUMBER AND FIND THERE AVERAGE

a=int(input("enter first digit : "))
b=int(input("enter seccond digit : "))
average=int((a+b)/2)
print(average)

#WAP INPUT TWO NUMBERS THEN GIVE THEM STATEMENT  OF TRUE OR FALSE

a=int(input("enter the first digit "))
b=int(input("enter the second digit "))
print(a>=b)
print(a<=b)

#another example of conditional statement
marks=int(input("enter your marks"))
if(marks>=90):
    grade="A"
elif(marks>=80):
    grade="B"
elif(marks>=70):
    grade="C"
else:
    grade="D"
    
print("grade of the student is : ",grade)

#NESTING EXAMPLE
age=int(input("enter your age"))
if(age>=18):
    if(age>=80):
        print("you can not drive")
    else:
        print("you can  drive")
else:
    print("you can drive")
        
# PRACTICE QUESTION
# WAP TO INPUT NO OR CHECK EVEN OR ODD
num=int(input("enterr you number : "))
if(num%2==0):
    print("number is even")
else:
    print("number is odd")
    

#WAP TO FIND THE GREATEST NUMBER FROM THREE NUMBERS
a=int(input("enter the first number : "))
b=int (input("enter the second number : "))
c=int(input("enter the third number : "))
if(a >= b and a >= c):
    print("a is greater",a)
elif(b >= c):
  print("b is greater",b)
else:
  print("c is greater")

#WAP TO CHECK THE MULTIPLE OF 7 OR NOT
num=int(input("enter the digit : "))
if(num%7==0):
 print("it is a multiple of 7")
else:
 print("it is not a multiple of 7")









    

