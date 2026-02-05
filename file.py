"""f= open("demo.txt","r")
data = f.read()
print(data)
f.close()
#read by line
f= open("demo.txt","r")
line1 = f.readline()
print(line1)
f.close()

#overwrite at th end of the file
f = open("demo.txt","a")
f.write("then i will move to js")
f.close
#overwrite at the starting of line with using r+
#with syntax
with open("demo.txt","w") as f:
    f.write("new data")

#deleting file
import os
os.remove("demo.txt")

#PRACTICE QUESTION 
with open("practice.txt","w") as f:
    f.write("hi everyone \n we are learning file i /o \n")
    f.write("using java \n i like programming in java")

#2 replace word java over python
with open("practice.txt","r") as f:
    data = f.read()


new_data = data.replace("java","python")
print(new_data)

with open("practice.txt","w") as f:
    f.write(new_data)   

#3
with open("practice.txt","r") as f:
    data=f.read()
    if(data.find("learning")):
        print("found")
    else:
        print("not found")

#4
def check_for_line():
    word = "learning"
    data = True
    line_no = 1
    with open("practice.txt","r") as f:
        while data:
            data = f.readline()
            if(word in data):
              print(line_no)
              return
            line_no += 1
    return -1

print(check_for_line() )  """


#5 basic
with open("practice.txt","r") as f:
    data=f.read()
    print(data)

    num=""
    for i in range(len(data)):
        if(data[i]==","):
            print(int(num))
            num=""
        else:
            num+=data[i]   


#another
count=0
with open("practice.txt","r")as f:
    data = f.read()
    print(data)  


    nums=data.split(",")
    for val in nums:
        if(int(val)% 2 ==0):
            count+=1
print(count)        
            




