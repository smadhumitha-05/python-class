# simple example code
# try:
#     print("try block is executing...")
# except:
#     print("some variables are not defined...")
# else:
#     print("else block is executing...")
# finally:
#     print("finally block is executting...")
    
# example 2 
# try:
#     print("try block is executing...")
#     print(userName)
#     print("10"+6)
# except NameError:
#     print("some variables are not defined...")
# except ValueError:
#     print("ValueError")
# else:
#     print("else block is executing")
# finally:
#     print("finally block is executing ")
    
# task 
# 1) Division by Zero
# try:
#     a=10
#     b=0
#     print(a/b)
# except ZeroDivisionError:
#     print("Error:Cannot divide by zero")

# 2) invalid integer input
# try:
#     num=int(input("Enter a integer:"))
#     print(num)
# except ValueError:
#     print("Error: Please enter a valid integer")

# 3) multiple exceptions
# try:
#     a=int(input("enter a first number:"))
#     b=int(input("enter a second number:"))
#     print(a/b)
# except ZeroDivisionError:
#     print("Error: Cannot divide by zero")
# except ValueError:
    # print("Error: Invalid input") 
    
# 4) list index handling
# numbers=[10,20,30,40,50]
# try:
#     index=int(input("enter a index value:"))
#     print(numbers[index])
# except IndexError:
#     print("Error:Index is out of range")
    
# 5) Dictionary key handling
# students={"Alice":85,"Bob":90,"John":78}
# try:
#     name=input("Enter name:")
#     print(students[name])
# except KeyError:
#     print("Student not found")

# 6) file not found
# try:
#     filename=(input("enter filename:"))
#     file=open(filename)
#     print(file)
# except FileNotFoundError:
#     print("File not found")
    
# 7)using finally
# try:
#     a=int(input("enter a first number:"))
#     b=int(input("enter a second number:"))
#     print(a/b)
# except ZeroDivisionError:
#     print("Cannot divide by zero")
# finally:
#     print("program execution completed")
    
# 8) using else
# try:
#     x=int(input("enter a value:"))
#     print(x*x)
# except ValueError:
#     print("Invalid Input")
# else:
#     print("Square")
    
# 9) safe calculator
# try:
#     a=int(input("Enter first number:"))
#     b=input("Enter operator:")
#     c=int(input("Enter second number:"))
#     if b=="/":
#         print(a/c)
#     else:
#         print("Invalid operator")
# except ZeroDivisionError:
#     print("Error: Cannot divide by zero")
    
# 10)age validation
# try:
#     check_age=int(input("enter age:"))
#     if check_age<0:
#         raise ValueError
# except ValueError:
#     print("Error: Age cannot be negative")
# else:
#     print("valid age:",check_age)

# 11) marks validation
# try:
#     marks=int(input("Enter marks:"))
#     if marks<0 or marks>100:
#         raise ValueError
# except ValueError:
#     print("Error: Marks must be between 0 and 100")
# else:
#     print("Marks accepted:",marks)
    
# 12) custom insufficient balance exception
# class InsufficientBalanceError(Exception):
#     pass
# balance=5000
# withdrawal=int(input("Withdrawal amount:"))
# try:
#     if withdrawal>balance:
#         raise InsufficientBalanceError
#     print("Withdrawal successful")
# except InsufficientBalanceError:
#     print("Error:Insufficient balance")

# 13)bank account validation
# class BankAccount:
#     def __init__(self,balance):
#         self.balance=balance
#     def withdraw(self,amount):
#         try:
#             if amount<=0:
#                 raise ValueError("Withdrawal amount must be positive")
#             if amount>self.balance:
#                 raise ValueError("Insufficient balance")
#             self.balance -=amount
#             print("withdrawal successful")
#         except ValueError as e:
#             print("Error:",e)
# account =BankAccount(10000) 
# account.withdraw(-500)   


# 14) multiple student records
# students={"Alice":85,"Bob":90,"John":75}
# for i in range(3):
#     name=input("Enter name:")
#     try:
#         print(name+"s marks:",students[name])
#     except KeyError:
#         print("Error:",name,"not found")
        
# 15) Exception handling in a loop
# while True:
#     try:
#         num=int(input())
#         if num==0:
#             print("Program stopped ")
#             break
#         print(num,"accepted")
#     except ValueError:
#         print("Error: Invalid input")
        
# 16)custom login exception
# class LoginError(Exception):
#     pass
# for i in range(3):
#     try:
#         user=input("Username:")
#         pwd=input("Password:")
#         if user!="admin" or pwd!="1234":
#             raise LoginError("Invalid username or password")
#         print("Login successful")
#         break
#     except LoginError as e:
#         if i==2:
#             print("Account locked")
        # else:
        #     print(e)
            
# 17) file data conversion
file=open ("numbers.txt","r")
for line in file:
    line=line.strip()
    try:
        number=int(line)
        print(number)
    except ValueError:
        print(f"Error:'{line}' is  not a valid number")
file.close()