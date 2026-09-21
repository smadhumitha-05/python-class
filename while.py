# while
# count=10
# i=1
# while i<=10:
#     print(i)
#     i+=1

# 1 print number 1 to 10
# i=1
# while i<=10:
#     print(i)
#     i+=1
    
# # 2 print number from 1 to n
# n=7
# i=1
# while i<=n:
#     print(i)
#     i+=1

# 3 print even number from 1 to 20
# count=20
# i=1
# while i<=count:
#     if i%2==0:
#         print(i)
#     i +=1

# 4 print odd number from 1 to 20
# count=20
# i=1
# while i<=count:
#     if i % 2 !=0:
#         print(i)
#     i+=1
    
# 5 print the square of each number from 1 to 10
# i=1
# while i<=10:
#     print(i*i)
#     i+=1

# 6 sum of 1 to 10 
# sum=0
# i=1
# while i<=10:
#     sum+=i
#     i+=1
# print(sum)

# 7 numbers divisible by 3 (1 to 30)
# i=1
# while i<=30:
#     if i% 3==0:
#         print(i)
#     i+=1

# # 8  multiple of 5 up to 50
# i=5
# while i<=50:
#     print(i)
#     i+=5
    
# 9 sum of even numbers 1 to 20
# sum=0
# i=1
# while i<=20:
#     if i %2==0:
#         sum+=i
#     i+=1
# print(sum)

# 10 sum of odd numbers 1 to 20 
# sum=0
# i=1
# while i<=20:
#     sum+=i
#     i+=2
# print(sum)

# 11 multiplication table of 7
# i=1
# while i<=10:
#     print("7 x","=", 7*i)
#     i+=1

# 12 factorial of 5
# fact=1
# i=1
# while i<=5:
#     fact*=i
#     i+=1
# print(fact)

# 13 reverse from 1 to 10
# i=10
# while i>=1:
#     print(i)
#     i-=1
    
# 14 count the digit of a number
# num=int(input("enter a number:"))
# count=0
# while num>0:
#     num//=10
#     count+=1
# print(count)

# 15 reverse a number
# num=int(input("enter a num:"))
# reverse=0
# while num > 0:
#     digit = num % 10
#     reverse =reverse*10 +digit
#     num//=10
# print(reverse)

# # 16 print a digit of a number
# num=str(9876)
# i=0
# while i <len(num):
#     print(num[i])
#     i+=1

# 17 sum of digit of a number
# num=564
# sum=0
# while  num>0:
#     sum=sum+ (num%10)
#     num=num//10
# print(sum)

# 18 calculate a power of a number
base=2
power=5
result=1
i=1
while i<=power:
    result*=base
    i+=1
print(result)