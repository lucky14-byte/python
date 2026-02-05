#string and numerric operate together with a *
a,b=2,5
wer="@"
print(2*wer*5)

#string and string can operate with +
a,b="2",5
wer="@"
print((a+wer)*b)

# Numeric value can operate with all arthmatic operator
a,b=2,4
c=6
print(a+b*c)

#arithmatic expression with integer and float will result in float
a,b=4,50.7
c=a*b
print(c)

# result of  divison operator with two integer will be float value
a,b=4,2
c=a/b
print(c)

# integer divison with float and int will give displayed float
a,b=1.5,3
c=a//b
print(c,a/b)

# floor gives you closet integer,which is lesser than or equal to float value
#result of (a//b) is eual to (a/b)

#floor gives closet integer of float value
a,b=21,6
c=a//b
print(c)

a,b=-21,6
c=a//b
print(c)

a,b=21,-6
c=a//b
print(c)

# remainder is negative when denominator is negative
a,b=-12,5
c=a%b
print(c)

a,b=12,-5
c=a%b
print(c)


