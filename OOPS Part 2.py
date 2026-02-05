"""class student:
    def __init__(self,name):
        self.name = name
s1 = student ("lucky")
print(s1.name) 
del s1.name
print(s1.name)    

class account:
    def __init__(self,acc_no,acc_pass):
        self.account_no = acc_no
        self.account_password = acc_pass # with the underscore we can private the object


   
acc1 = account("83782467","lucky143")

print(acc1.account_no)
print(acc1.account_password)"""

#class method
class person:
    name ="lucky"
   # def changename(self,name):
     #   self.__class__.name = name # we can write person.name instead of this..
    @classmethod
    def changename(cls ,name):
        cls.name = name



p1=person()
p1.changename("arun")
print(p1.name)
print(person.name)

#property
class student :
    def __init__(self,phy,chem,math):
        self.phy = phy
        self.chem = chem
        self.math = math
       # self.percentage = str ((self.phy + self.chem +self.math) /3) +"%"

        #def calcpercentage(self):
        #  self.percentage = str((self.phy + self.chem + self.math)/3) +"%"  
          
    @property
    def percentage(self):
         return str((self.phy + self.chem + self.math) /3) + "%"

student1 = student (98,97,99)
print(student1.percentage)

student1.phy = 86
print(student1.phy)
#student1.calcpercentage()
print(student1.percentage)

class complex:
    def __init__(self,real,img):
        self.real = real
        self.img = img
    def shownumber (self):
        print(self.real,"i+" , self.img,"j")

    def __add__(self , num2):  # adding dunder function __add__
        newreal = self.real + num2.real
        newimg = self.img + num2.img
        return complex (newreal ,newimg)  

num1 = complex(1,3)
num1.shownumber()

num2 = complex(4,5)
num2.shownumber()


num3= num1 + num2        #num3=num1.add(num2)
num3.shownumber()

#practice questionn

class circle:
    def __init__(self,radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius **2

    def perimeter(self):
        return 2 * 3.14*self.radius

c1 = circle(3)
print(c1.area())
print(c1.perimeter())        


#question

class employee:
    def __init__(self,role,dept,salary):
        self.role = role
        self.dept = dept 
        self.salary = salary

    def showdetails(self):
        print("role = " ,self.role )
        print("dept = ", self.dept)
        print("salary = ",self.salary)



class engineer(employee):
    def __init__(self,name,age):
        self.name = name
        self.age = age 
        super().__init__("engineer","IT","75,000")       

#e1 = employee ("accountant", "finance","60,000")
#e1.showdetails()      
eng1 = engineer ("lucky",21)
eng1.showdetails()

#question
class order:
    def __init__(self,item,price):
        self.item = item
        self.price = price

    def __gt__(self,order2):
        return self.price > order2.price    

order1 = order("chips",20)
order2 = order("kurkure",10) 

print(order1 > order2)




