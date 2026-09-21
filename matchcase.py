# name=input("enter a name:")
# match name:
#     case "a"|"e"|"i"|"e"|"u" :
#         print("the given letter is vowels in lower case")
#     case "A"|"E"|"I"|"O"|"U" :
#         print("the given letter is vowels in uppercase")
#     case _:
#          print ("no vowels")
          
# match case
# day=7
# match day:
#     case 1:
#         print("monday")
#     case 2:
#         print("tuesday")
#     case 3:
#         print("wednesday")
#     case _:
#         print("invalid")

# 1 check a number is even or odd
# num=int(input("enter a value:"))
# match num % 2:
#     case 0:
#         print("even number")
#     case 1:
#         print("odd number")
        
# 2 check a number is positive,negative or zero
# n=int(input("enter a value:"))
# match True:
#     case _ if n>0:
#         print("positive")
#     case _ if n<0:
#         print("negatvie")
#     case _:
#         print("zero")
        
# 3 simple calculator
# a=int(input("enter first number:"))
# b=int(input("enter second number:"))
# op=input("enter a operator:")
# match op:
#     case "+":
#         print(a+b)
#     case "-":
#         print(a-b)
#     case "*":
#         print(a*b)
#     case "/":
#         print(a/b)
#     case _:
#         print("invalid operator")
    
# 4 check a day is a weekdays or weekend
# day=input("enter a day:")
# match day:
#     case "Monday"|"Tuesday"|"Wednesday":
#         print("weekdays")
#     case "Saturday"|"Sunday":
#         print("weekend")

# 5 Grading system
# mark=int(input("enter a mark:"))
# match True:
#     case _ if mark >= 90:
#         print("Grade A")
#     case _ if mark >= 80:
#         print("Grade B")
#     case _ if mark >= 70:
#         print("Grade C")
#     case _ if mark >=60:
#         print("Grade D")
#     case _:
#         print ("Fail")

# 6 display the month name based on a month number
# month=int(input("enter a month number:"))
# match month:
#     case 1:
#         print("January")
#     case 2:
#         print("February")
#     case 3:
#         print("March")
#     case 4:
#         print("April")
#     case 5:
#         print("May")
#     case 6:
#         print("June")
#     case 7:
#         print("July")
#     case 8:
#         print("August")
#     case 9:
#         print("September")
#     case 10:
#         print("October") 
#     case 11:
#         print("November")
#     case 12:
#         print("December")       
    
 # 7 check a character is a vowel or consonant
# ch=input("enter a character:")
# match ch:
#     case "a"|"e"|"i"|"o"|"u"|"A"|"E"|"I"|"O"|"U":
#         print("vowels")
#     case _:
#         print("consonant")

# 8 traffic signal colors (action)
# color=input("enter a color:")
# match color.lower():
#     case "red":
#         print("stop")
#     case "yellow":
#         print("ready")
#     case "green":
#         print("Go")  

# 9 check leap year
# year=int(input("enter a year:"))
# match True:
#     case _ if year % 400==0:
#         print("leap year")
#     case _ if year % 100==0:
#         print("not a leap year")
#     case _ if year % 4==0:
#         print("leap year")
#     case _:
#         print("not a leap year")
        
# 10 categorize a person based on age group
# age=int(input("enter a age:"))
# match True:
#     case _ if age>=0 and age <=12:
#         print("child")
#     case _ if age>=13 and age <=19:
#         print("Teen")
#     case _ if age>=20 and age <=59:
#         print("adult") 
#     case _ if age >=60:
#         print ("senior")
#     case _:
#         print("invalid age")
        
# 11 check a number lies between 1 and 10
# n=int(input("enter a value:"))
# match True:
#     case _ if n>=1 and n<=10:
#         print("number is between 1 and 10")
#     case _:
#         print("number is not between 1 and 10")   

# 12 validate a username and password
# userName="madhu"
# password="1234"
# match True:
#     case _ if userName=="madhu" and password=="1234":
#         print("login successfully")
#     case _:
#         print("invalid username or password")

# 13 identify a shape name based on the number of sides
# side=int(input("enter a side:"))
# match side:
#     case 3:
#         print("Triange")
#     case 4:
#         print("Quadrilateral")
#     case 5:
#         print("pentagon")
#     case 6:
#         print("Hexogon")
#     case _:
#         print("invalid shape")
        
 # 14 check a number is divisble by both 3 and 5
# num=int(input("enter a number:"))
# match True:
#     case _ if num % 3==0 or num % 5==0:
#         print("divisible by both 3 and 5")
#     case _:
#         print("not divisible by both 3 and 5")
        
# 15 classify a number as positive even, positive odd, zero or negative
num=int(input("enter a value:"))
match True:
    case _ if num>0 and num%2==0:
        print("positive even")
    case _ if num>0 and num% 2!=0:
        print("positive odd")
    case _ if num==0:
        print("zero")
    case _:
        print("negative")
    