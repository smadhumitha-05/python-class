# num1=20
# num2=30
# def multiple_or_sum(num1,num2):
#     product=num1*num2
#     if product<=1000:
#         return product
#     else:
#         return num1+num2
# result=multiple_or_sum(20,30)
# print("the result is",result)

# 2)string indexing and even slicing
# word="pynative"
# print("Original String is pynative printing only even index chars")

# for i in range(len(word)):
#     if i%2==0:
#         print(word[i])
        
# 3)string slicing and substring removal
# text="pynative",4
# def remove_char(word,n):
#     return word[n:]
# print(remove_char("pynative",4)) 

# 4) variable swapping
# a=5
# b=10
# result=a,b=b,a
# print(result)

# 5) calculating factorial with a loop
# number=5
# fact=1
# for i in range(1,number+1):
#     fact*=i
# print("The factorial of 5 is",fact)
    
# 6) list manipulation add and remove
# fruits=["apple","banana","cherry","date","elderberry"]
# fruits.append("fig")
# fruits.pop(1)
# print(fruits)

# 7) string reversal
# text="Python"
# reverse=text[::-1]
# print("Reversed:",reverse)

# 8) vowel frequency counter
# sentence="Learning Python is fun!"
# count=0
# vowels="aeiouAEIOU"
# for i in sentence:
#     if i in vowels:
#         count+=1
# print("Number of vowels:",count)

# 9) finding extremes(min/max)
# nums=[45,2,89,12,7]
# largest=max(nums)
# smallest=min(nums)
# print("Largest:",largest)
# print("Smallest:",smallest)

# 10) removing duplicates from a list
# data=[1,2,2,3,4,4,5]
# set1=set(data)
# set2=list(set1)
# print("Unique list:",set2)

# 11)list comparison and boolean logic
# numbers_x=[10,20,30,40,10]
# numsbers_y=[75,65,35,75,30]
# if numbers_x[0]==numbers_x[-1]:
#     print("Given list: [10,20,30,40,10]","| result is",True)
# else:
#     print("Given list:[10,20,30,40,10]","| result is",False)
    
# if numsbers_y[0]==numsbers_y[-1]:
#     print("Given list:[75,65,35,75,30]","| result is",True)
# else:
#     print("Given list:[75,65,35,75,30]","| result is",False)
    
# 12)filtering lists with conditional Logic
# nums=[10,20,33,46,55]
# print("Divisible by 5:")
# for i in nums:
#     if i %5==0:
#         print(i,end=" ")
    
# 13)substring frenquency analysis
# text="Emma is good deleloper. Emma is a writer"
# count1=text.count("Emma")
# print("Emma appeared",count1,"times")

# 14) nested loops for pattern generation
# for i in range(1,6):
#     for j in range(i):
#         print(i,end=" ")
#     print()

# 15) Numerical palindrome check
# numbers="121"
# reverse=""
# for i in numbers:
#     reverse=i+reverse
# if numbers==reverse:
#     print("Number 121 is palindrome number ")
# else:
#     print("Numbers 121 is not palindrome number")
    
# 16) merging lists with parity filtering
list1=[10,20,25,30,35]
list2=[40,45,60,75,90]
newlist=[]
for i in list1:
    if i %2==0:
        newlist.append(i)
for i in list2:
    if i%2!=0:
        newlist.append(i)
print(newlist)        
    
# 17) 
