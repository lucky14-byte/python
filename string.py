# WE CAN SUM TWO STRING USUALLY
str1="lucky"
str2=" prajapati"
print(str1+str2)

#WE CAN ALSO FIND LENGTH OF A STRING 
str1="lucky"
len=len(str1)
print(len)

#WE CAN ALSO ADD LENGTH OF TWO STRING

str1="lucky"
str2=" prajapati" #in length space also counted
str3=str1+str2
print(str3)
print(len(str1))
print(len(str2))
print(len(str3))

#INDEXING
str="lucky"
ch=str[3]
print(ch)
#SLICING -accessing the parts of string
str="lucky prajapati"
print(str[2:6]) #here len also valid of string like len(str) and for counted from last we can use negative numbers
#FUNCTIONS OF STRING
print(str.endswith("ti"))
print(str.capitalize()) #for permanent capitalization we can  use str=str.capitalize
print(str.replace("p","l"))
print(str.find("p"))
print(str.count("p"))

#PRACTICE QUESTIONS
#WAP INPUT STRING AND FIND OUT LENGTH

name=input("enter your name")
print(name)
len=len(name)
print(len)


#WAP FIND THE OCCURANCE OF $ FROM STRING
str="string"
print(str.count("$"))
