##conditional statements
##1 postive,negative or zero
num=int(input("enter your value:"))
if(num>0):
    print("positive")
elif(num<0):
    print("negative")
else:
    print("zero")

##2 greatest number of three
a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
c=int(input("enter the third number:"))
if(a>=b and a>=c):
    print("greatest number is:",a)
elif(b<=a and b>=c):
    print("greatest number is:",b)
else:
    print("greatest number is:",c)

##3 grade calculator
mark=int(input("enter your mark:"))  

if(mark>90):
    print("grade a")
elif(mark>75):
    print("grade b")
elif(mark>60):
    print("grade c")
else:
    print("fail")

##4 number is zero,even or odd
num=int(input("enter your value:"))
if(num==0):
    print("zero")
elif(num%2==0):
    print("even")
else:
    print("odd")

##5 type of triangle(by sides)(equilateral triangle, isosceles triangle,scalene triangle)
a=int(input("enter first side:"))
b=int(input("enter second  side:"))
c=int(input("enter third side:"))
if(a==b and b==c):
    print("equilateral triangle")
elif(a==b or b==c or a==c):
    print("isosceles triangle")
else:
    print("scalene triangle")

##6 simple calculator
a=int(input("enter first number:"))
b=int(input("enter second number:"))
op=input("enter operator(+,-,*,/):")
if(op=="+"):
    print("result=",a+b)
elif(op=="-"):                                         
    print("result=",a-b)
elif(op=="*"):
    print("result=",a*b)
elif(op=="/"):
    print("result=",a/b)
else:
    print("invalid operator")

##7 check leap year
year=int(input("enter a year:"))
if(year%400==0)or(year%4==0 and year% 100!=0):
    print("leap year")
else:
    print("not a leap year")
    
##8 check whether a character is a vowel
character=input("enter a character:")
if(character in "aeiouAEIOU"):
    print("vowel")
else:
    print("consonant")

##9 whether a number is a multiple of 3
number=int(input("enter your value:"))
if(number%3==0):
    print("multiple of 3")
else:
    print("not multiple of 3")

##10 whether a person is a child,teen, adult,or senior
age=int(input("enter your age:"))
if(age<13):
    print("child")
elif(age<20):
    print("teen")
elif(age<60):
    print("adult")
else:
    print("senior")

##11 smallest of three numbers
a=int(input("enter first value:"))
b=int(input("enter second value:"))
c=int(input("enter third value:"))
if(a<=b and a<=c):
    print("smallest num is:",a)
elif(b<=c  and b<=a):
    print("smallest num is:",b)
else:
    print("smallest num is:",c)


    
    




    
    






    



























    
