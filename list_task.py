# # 1 print all element in a list
# myList=[23,43,12,5,43]
# for i in myList:
#     print(i)

# # 2 print only even number 
# numberData=[2,43,23,44,8,92]
# for i in numberData:
#     if i%2==0:
#         print(i)

# # 3 print only odd numbers
# values=[3,5,7,9,4,2,8]
# for i in values:
#     if i %2!=0:
#         print(i)

# # 4 find the sum of all elements
# myNumbers=[12,25,21,16,18]
# sum=0
# for i in myNumbers:
#     sum+=i
# print(sum)

# # 5 find the largest number
# myData=[23,12,3,56,76,48,79]
# largest=myData[0]
# for i in myData:
#     if i > largest:
#         largest = i
# print(largest)

# # 6 find the smallest number
# myNumber=[47,37,34,22,21,24]
# smallest=myNumber[0]
# for i in myNumber:
#     if i< smallest:
#         smallest=i
# print("smallest number:",smallest)

# # 7 count how many positive numbers in a list
# values=[-2,4,-5,3,-7]
# count=0
# for i in values:
#     if i>0:
#         count+=1
# print(count)

# # 8 count how many negative numbers in a list
# data=[-2,5,3,-5,-1]
# count=0
# for i in data:
#     if i<0:
#         count+=1
# print(count)

# # 9  program to reverse a list
# numList=[23,44,56,27,43,19]
# for i in range(len(numList)-1,-1,-1):
#     print(numList[i])
    
# # 10 count how many even and odd numbers in a list
# myList=[3,56,23,6,8,9,12]
# evencount=0
# oddcount=0
# for i in myList:
#     if i%2==0:
#         evencount+=1
#     else:
#         oddcount+=1
# print("even:",evencount)
# print("odd:",oddcount)

# # 11 find and print the index of a specific value
# myData=[4,24,54,55,33,35]
# for i in range(len(myData)):
#     if myData[i]==24:
#         print(i)

# # 12 replace all negative numbers in a list with 0
# data=[-4,-6,3,7,-2]
# for i in range(len(data)):
#     if data[i]<0:
#         data[i]=0
# print(data)

# # 13 print all numbers greater than 50 
# mydata=[35,37,47,38,68,78,90,51,84]
# for n in mydata:
#     if n>50:
#         print(n)
        
# # 14 create a new list containing the squares of each element
# values=[4,2,5,3]
# squarelist=[]
# for i in values:
#     squarelist.append(i*i)
# print(squarelist)

# # 15 print all duplicate values in a list
# data=[33,67,43,2,34,2,67]
# for i in data:
#     if data.count(i)>1:
#         print(i)
        
# # 16  print list elements until the number 50 appears
# list=[45,46,36,50,63,77]
# for i in list:
#     if i==50:
#         break
#     print(i) 
    
# # 17 count how many numbers in a list are divisible by 5
# list=[25,15,10,32,56,20]
# count=0
# for i in list:
#     if i%5==0:
#         count+=1
# print(count)

# # 18 find the second largest number in a list
myNumber=[545,755,345,677,322,556]
largest=0
second=0
for i in myNumber:
    if i>largest:
        second=largest
        largest=i
    elif i>second:
        second=i
print(second)

# # 19 check a list is sorted in ascending order
# mylist=[23,41,23,45,21,30]
# issorted=True
# for i in range(len(mylist)-1):
#     if mylist[i]>mylist[i+1]:
#         issorted=False
#         break
# print(issorted)

# # 20 find the sum of only the even numbers in a list
# # data=[2,4,3,5,6,13,24]
# # sum=0
# # for i in data:
# #     if i%2==0:
# #         sum+=i
# # print(sum)