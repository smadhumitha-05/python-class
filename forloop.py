##FOR LOOP
##examples
##stop
##for i in range(5):
##    print(i)
##start
##for i in range(1,15):
##    print(i)
##step
##for i in range(0,15,2):
##    print(i)

##string
##name="Madhu"
##for n in name:
##    print(n)

##list
mylist=[23,55,34,25,12,34]
for i in mylist:
   print(i)

##for even number
##for i in range(1,16):
##    if i%2==0:
##        print(i)

## greatest number
##mylist=[44,56,35,25,66,4,3]
##for i in mylist:
##    if i>25:
##        print(i)

##sum
##num=[55,66,34,3,5,77,3]
##sum=0
##for i in num:
##    sum +=i
##print(sum)

## practice questions
##1 print 1 to 10
for i in range(1,11):
    print(i)

##2 print even numbers 1 to 20
for i in range(2,21,2):
    print(i)

##3 print odd numbers 1 to 20
for i in range(1,21,2):
    print(i)
    
##4 reverse order 10 to 1
for i in range(10,0,-1):
    print(i)

##5 square of numbers 1 to 10
for i in range(1,11):
    print(i*i)

##6 mutiple of 5 up to 50
for i in range(5,51,5):
    print(i)

##7 sum of 1 to 10
sum=0
for n in range(1,11):
    sum+=n
print(sum)

##8 sum of even number 1 to 20
sum=0
for i in range(1,21):
    if i%2==0:
        sum+=i
        
print(sum)

##9 sum of odd numbers 1 to 2
sum=0
for i in range(1,21,2):
    sum+=i
print(sum)

##10 multiplication table of 7
for i in range(1,11):
    print("7x",i,"=",7*i)

##11 numbers divisible by 3 (1 to 30)
for i in range(1,31):
    if i%3==0:
        print(i)

##12 factorial of 5
num=5
factorial=1
for i in range(1,num+1):
    factorial*=i
print(factorial)

##13 print 1 to n
n=20
for i in range(1,n+1):
    print(i)

##14 count digits
n=678542
count=0
for i in str(n):
    count+=1
print(count)

##15 reverse a number
n=567890
for i in str(n)[::-1]:
    print(i,end="")
    
##16 print digits
n=24543
for i in str(n):
    print(i)

##17 sum of digits of a number
n=32486
sum=0
for i in str(n):
    sum+=int(i)
print(sum)

##18 power of a number
n=4
power=5
result=1
for i in range(power):
    result*=n
print(result)

##19 prime check number






























    
































