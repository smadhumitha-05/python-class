# tuple task
# 1 create a tuple 
myTuple=(20,"madhu",41.5)
print(myTuple)

# 2 acess the second element
myTuple=(5,10,15,20)
print(myTuple[1])

# 3 slice tuple
data=(1,2,3,4,5)
print(data[3:])

# 4 concatenate the tuple
values1=(1,2)
values2=(3,4)
print(values1 + values2)

# 5 repeat the tuple three times
tuple=(7,8)
print(tuple*3)

# 6 check 15 is present
myData=(10,20,15,25)
if 15 in myData:
    print("15 is present")
else:
    print("15 is not present")
    
# 7 find the length
mytuple=(3,6,9,12)
print(len(mytuple))

# 8 find the maximum and minimum values
data=(4,1,8,3)
print("maximum:",max(data))
print("minimum:",min(data))

# 9 convert the list into a tuple
list=[1,2,3,4]
mytuple=tuple(list)
print(mytuple)

# 10 convert the tuple into a list
tuple=(10,20,30)
list=list(tuple)
print(list)

# 11 find the index of the element 30 
myTuple=(10,20,30,40)
print(myTuple.index(30))

# 12 count how many times 2 appears
tuple=(2,3,2,4,2)
print(tuple.count(2))

# 13 unpack the tuple 
myTuble=(100,200,300)
a,b,c=myTuble
print(a)
print(b)
print(c)

# 14 swap the values of two tuples
tuple=(1,2)
tuple2=(3,4)
tuple,tuple2=tuple2,tuple
print(tuple)
print(tuple2)

# 15 create a tuple contains two other tuple
tuple=(1,2)
tuple2=(3,4)
mytuple=(tuple,tuple2)
print(mytuple)

# 16 access the number 4 from nested tuple
myTupl=((1,2),(3,4))
print(myTupl[1][1])

# 17 find the sum of all numbers
data=(5,10,15)
print(sum(data))

# 18 sort the elements 
values=(40,10,30,20)
sorted=tuple(sorted(values))
print(sorted)

# 19 reverse the elements 
tuple=(1,2,3,4,5)
print(tuple[::-1])

# 20 check all elements are identical
mytuble=(5,5,5,5)
if mytuble.count(5)==len(mytuble):
    print("all elements are identical")
else:
    print("elements are not identical")