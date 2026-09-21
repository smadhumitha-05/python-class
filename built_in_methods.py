# # 1 map()
# # myData=[1,2,3,4,5]
# # def square(a):
# #     return a*a
# # squareData=map(square,myData)
# # print(list(squareData))

# # # map with lambda function
# # result=map(lambda a:a*a,myData)
# # print(list(result))

# # # map with multiple iterable
# # list1=[1,2,3,4]
# # list2=[10,20,30,40,50]
# # added=map(lambda x,y:x+y,list1,list2)
# # print(list(added))

# # # 2 filter()
# # myNum=[1,2,3,4,5]
# # def evennum(x):
# #     return x%2==0
# # filterData=filter(evennum,myNum)
# # print(list(filterData))

# # # filter with lambda function
# # myData=[1,2,3,4,5]
# # result=map(lambda x:x%2==0,myData)
# # print(list(result))

# # # 3 educe())
# # from functools import reduce
# # numbers=[1,2,3,4,5]
# # reduceData=reduce(lambda acc,cur: acc+cur ,numbers,10)
# # print(reduceData)

# #task
# # 1) double all numbers map()
# numbers=list(map(int,input("enter a values:").split()))
# result=map(lambda a:a*2,numbers)
# print(list(result))

# # 2) square all numbers map()
# squareData=[2,3,4,5]
# result=map(lambda x:x*x,squareData)
# print(list(result))

# # 3) convert strings to integers map()
# string=["10","20","30","40"]
# result= list(map(int,string))
# print(result)

# # 4) convert names to uppercase map()
# names=["john","alice","bob"]
# result=list(map(str.upper,names))
# print(list(result))

# # 5) find length of each word
# word=["apple","banana","kiwi"]
# result=list(map(len,word))
# print(result)

# # 6)filter even numbers
# numbers=[1,2,3,4,5,6]
# result=filter(lambda x:x%2==0,numbers)
# print(list(result))

# # 7) filter odd numbers 
# myData=[1,2,3,4,5,6]
# result=filter(lambda a:a %2!=0,myData)
# print(list(result))

# # 8)filter positive numbers
# mynum=[-5,-2,0,3,8]
# result=filter(lambda n:n>0,mynum)
# print(list(result))

# # 9)filter words longer than 4 characters
# words=["cat","elephant","dog","tiger"]
# result=filter(lambda x:len(x)>4,words)
# print(list(result))

# # 10)extract vowels from a string filter()
# text="programming"
# result=filter(lambda x:x in "aeiou",text)
# print(list(result))

# from functools import reduce
# # 11) sum of all numbers 
# nums=[1,2,3,4,5]
# result=reduce(lambda x,y:x+y,nums)
# print(result)

# # 12) product of all numbers
# numbers=[1,2,3,4]
# result=reduce(lambda x,y:x*y,numbers)
# print(result)

# # 13) find maximum number
# mynum=[4,10,7,25,3]
# result=reduce(max,mynum) 
# print(result)

# # 14) find minimum number
# numbers=[4,10,7,25,3]
# result=reduce(min,numbers)
# print(result)

# # 15)join words into a sentence
# words=["python","is","awesome"]
# result=reduce(lambda x,y:x+" "+y,words)
# print(result)

# # 16)square only even numbers
# numbers=[1,2,3,4,5,6]
# even=filter(lambda x:x%2==0,numbers)
# result=map(lambda x:x*x,even)
# print(list(result))

# # 17) sum of even numbers
# numbers=[1,2,3,4,5,6]
# even=filter(lambda a:a%2==0,numbers)
# result=reduce(lambda a,b:a+b,even)
# print(result)

# # 18)count words with length greater than 3
words=["cat","apple","dog","banana"]
result=filter(lambda x:len(x)>3,words)
print(list(result))

# # 19)sum of squares of odd numbers
# numbers=[1,2,3,4,5]
# odd=filter(lambda x:x%2!=0,numbers)
# square=map(lambda x:x*x,odd)
# result=reduce(lambda x,y:x+y,square)
# print(result)

# # # 20) sum cubes of even numbers
# numbers=[1,2,3,4,5,6]
# even=filter(lambda x:x%2==0,numbers)
# cube=map(lambda x:x**3,even)
# result=reduce(lambda x,y:x+y,cube)
# print(result)