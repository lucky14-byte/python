
#PRACTICE QUESTIONS
#question 1
dict={
    "cat" :"a small animal",
    "table" :["furniture","wooden"],
}
print(dict)
#question 2
set = {"python","java","c++","c","python","java","c++","javascipt","java","python"}
print(len(set))
#question 3
marks ={}
x = int(input("phyics : "))
marks.update({"physics":x})
y = int(input("chemistry : "))
marks.update({"chemistry":y}) 
z = int(input("maths : "))
marks.update({"maths":z})
print(marks)

#question 4
values ={9,9.0}#if we "9.0"enter the print it will print exact value
print(values)

values = {
    ("float",9.0),
    ("int",9),
}
print(values)