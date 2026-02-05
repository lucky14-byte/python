#LIST 
"""marks=[45.7,78.8,90.3,67]
print(marks)
print(type(marks))
print(len(marks))
#we can get the marks by value
print(marks[3])
#WE CAN PRINT DIFFERENT TYPE OS DATA LIKE INT,CHAR,FLOAT IN LIST 


# LIST IS A MPUTABLE[THING CAN CHANGE]
student = [ "arjun ",98.7,"delhi"]
student[0]="shatakshi"
print(student)


# LIST METHODS

#append methods = add a digit into the last of list

list=[4,5,6]
list.append(9)
print(list)

#SORT = arrange in perfect order like ascending or desending order

list=[6,7,9,4,6]
print(list.sort(reverse=True)) #if we want to arrange in decending order then we use {reverse=True}
print(list) #we can also arrange the list of alphabet

#REVERSE METHOD = IT REVERSE THE WHOLE LIST

print(list.reverse()) 
print(list)

#INSERT METHOD =IT CAN INSERT THE DIGIT BETWEEN TWO DIGIT

print(list.insert(3,2))
print(list)

#remove method remove the element

print(list.remove(7))
print(list)

# POP METHOD = IT CAN DELETE PERTICULAR ELEMENT

list.pop(1)# it can remove according to index numbering
print(list)


# TUPLES
#tuple exactly like list but only the difference is of we use paranthesis () in tuple and it is a immutable
tup=(4,5,8,5) # if we want to show as tuple so wee have to use ,
print(type(tup))
print(tup[1])#output 5
# it also use as slicing method
print(tup[0:2])#output [4,5]

#TUPLE METHOD 
# TO FIND ANY NO OF ELEMENT
print(tup.index(5)) # OUTPUT 1 it show where that element allocated
print(tup.count(5))# output 2 it count how many times element repeated

# PRACTICE
#WAP TO ENTER THW USER 3 MOVIES AND STORED IN LIST
num1=str(input("enter the first movie : "))
num2=str(input("enter the second movie : "))
num3=str(input("enter the third movie : "))
list = [num1,num2,num3]
print(list)

# OR WE CAN ALSO DO THIS
movies=[]
mov1=input("enter the first movie : ")
mov2=input("enter the second movie : ")
mov3=input("enter the third movie : ")
movies.append(mov1)
movies.append(mov2)
movies.append(mov3)
print(movies)"""

# WAP TO CHECK THE PALINDROME [USING COPY METHOD]
# LETS INPUT TWO LIST
# if we have do not created the list by user then we only create a simple list then wee ignore the spilt method 

# we can also use the copy method to check the palindrome  

n=input("enter the element of list : ") # we enterred element by user first
list1 = n.split()# we change our string into list with this spilt method
copy_list1=list1.copy()
copy_list1.reverse()
if(copy_list1==list1):
    print("palindrome")
else:
    print("not palindrome")

#WAP TO COUNT NUMBER OF STUDENT GRADE OF "A" 
GRADE = ("A", "B", "A", "C", "A", "B", "A")
print(GRADE.count("A"))

#WAP TO SORT THE ABOVE LIST 
grade=["A", "B", "A", "C", "A", "B", "A"]
grade.sort()
print(grade)

