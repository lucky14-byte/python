"""class student:  #class
 #college_name="abc college" //class attribute
   
    def __init__(self,name): #constructor always called by self
        self.name=name #obj attribute

    #methods adding function
    def hello(self):
        print("hello student",self.name)
    
   

s1 = student("lucky") #object
s1.hello()   

#abstraction
class car :
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False

    def start(self):
        self.clutch = True
        self.acc = True
        print("car started....")

car1 = car()
car1.start()   """       


#practice

class account:
    def __init__(self,bal,acc):
        self.balance = bal
        self.account_no = acc

    #debit method

    def debit(self,amount):
        self.balance  -= amount
        print("Rs. ",amount,"was debited")
        print("total balance = ",self.get_balance())

    def credit(self,amount):
        self.balance +=amount
        print("Rs. ",amount,"was credited")
        print("total balance = ",self.get_balance())


    def get_balance(self):
        return self.balance           


acc1 = account(2000,6723467247298) 
acc1.debit(1000)
acc1.credit(5000)


 
 