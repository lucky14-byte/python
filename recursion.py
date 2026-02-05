#recursive function
"""def show(n):
        if(n==0): #base case
                return
        print(n)  
        show(n-1)

show(5)  

#return n!
#fact = (n-1)!*n
def fact(n):
  if(n==0 or n==1):
        return 1
  else:
        return n*fact(n-1)
  
print(fact(3))"""

#practice question
def cal_sum(n):
    if(n==0):
        return 0
    return cal_sum(n-1) + n
sum = cal_sum(3)
print(sum)

#question2
def print_list(list ,idx=0):
    if(idx==len(list)):
        return
    print(list[idx])
    print_list(list,idx+1)

fruit = ["mango","apple","banana"]


print_list(fruit)
    

 
    
        

