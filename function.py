#function defination
"""def cal_sum(a,b):
    sum= a + b
    print(sum)
    return sum

cal_sum(2,5) #function call #arguments

def sayhello():
    print("hello")

sayhello()
    
#def sayhello():
# print("hello")
# output = sayhello()
# print(output)  #it gives non in output  

#average of 3 numbers


def cal_avg(a,b,c):
    sum = a + b + c
    avg = sum /3 
    print(avg)
    return avg


cal_avg(1,2,3)

print("lucky",end =" ") # sep =" "
print("prajapati") #end= \n
# default parameter
def cal_product(a,b): #a=1,b=2
    print(a*b)
    return a*b

cal_product()

# practice questions 

#question
#waf to print length of a list
city =["noida","delhi","mumbai"]
def print_len(list):
    print(len(list))

print_len(city) 

# waf to print the elements of a list in a single line.(liast is the parameter)
def print_list(list):
    for item in list:
        print(item,end =" \n")

print_list(city)    


#question 3
#WAF to find the factorial of n.(n is the parameter)

def cal_fact(n):
    fact =1
    for i in range(1,n+1):
        fact*=i
        print(fact)

cal_fact(6)   


# waf to convert USD to INR
def converter(usd_val):
    inr_val = usd_val * 83
    print(usd_val,"USD = ",inr_val,"INR")


currency = int(input("enter the currency : "))
converter(currency)    """
#question
def even_or_odd(num):
    if num % 2 == 0:
        return "even"
    else:
        return "odd"

number = int(input("Enter a number: "))
result = even_or_odd(number)
print(result)

print(even_or_odd(2))




