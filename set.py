# my_set={1,2,3,4,6,2,5,}
# print(my_set)

# unordered,unindexed
# myset={"madhu","kar","jemi","narmadha"}
# print(myset)
# print(len(myset))

# # Methods
# # 1) add
# a={1,2,3}
# a.add(4)
# print(a)
# # 2) clear()
# myset={1,2,3,45,7}
# myset.clear()
# print(myset)
# # 3) copy()
# a={1,2,3,4}
# b=a.copy()
# print(b)
# # 4 discard()
# set={1,2,3}
# set.discard(2)
# print(set)
# # 5 remove()
# myset={1,2,3,4}
# myset.remove(2)
# print(myset)
# # 6 pop()
# a={10,12,14}
# x=a.pop()
# print(x)
# print(a)
# # 7 update()
# a={1,2,3}
# b={4,5}
# a.update(b)
# print(a)
# # 8 union()
# a={1,2,3}
# b={3,4,5}
# print(a.union(b))
# # 9 intersection
# myset1={1,2,3}
# myset2={2,4,5}
# print(a.intersection(myset2))
# # 10 difference
# x={1,2,3,4}
# y={2,3,4,5}
# print(x.difference(y))
# # 11 syemmetric_difference()
# a={1,2,3}
# b={2,3,4}
# print(a.symmetric_difference(b))
# # 12 intersection_update()
# a={1,2,3}
# b={2,3,4}
# a.intersection_update(b)
# print(a)
# # 13 symmetric_difference_update()
# a={"madhu","narmadha","sri"}
# b={"sri","kaviya","madhu","kavitha"}
# a.symmetric_difference_update(b)
# print(a)
# # 14 isdisjoint()
# a={10,20,30}
# b={20,30,40}
# print(a.isdisjoint(b))
# # 15 issubset()
# a={1,2}
# b={1,2,3}
# print(a.issubset(b))
# 16 issuperset()
# a={10,20,30}
# b={20,30,40}
# print(a.issuperset(b))

#Task
# 1)common elements in two lists
list1=[1,2,3,4,5]
list2=[2,3,7,6,4]
def common_elements(list1,list2):
    return set(list1).intersection (set(list2))
print(common_elements(list1,list2))

# 2)unique words from a sentence
sentence="python is easy, and python is useful"
words=sentence.replace(",","").replace(".","").split()
result=[]
for i in words:
    if words not in result:
       result.append(i) 
print(result)

# 3)return the largest subset with even numbers
def  even_subset(numbers):
    even=[x for x in numbers if x%2==0]
    odd=[x for x in numbers if x%2!=0]
    if len(odd)%2==0:
        return set(numbers)
    odd.remove(odd[0])
    return set(even + odd)
numbers=[1,2,3,4,5]
print(even_subset(numbers))

# 4)check if two sets are equal
set1={1,2,3,4,5}
set2={1,5,6,7,8}
if set1.difference(set1)==set()and set2.difference(set1)==set():
    print("equal")
else:
    print("not equal")
    
# 5)find the intersection of multiple sets
set1={1,2,3,4,6,7}
set2={2,4,5,7,8,8}
set3={1,2,3,4,8,5}
print(set1.intersection(set2,set3))

# 6) find the set difference of multiple sets
myset1={1,2,3,5,6}
myset2={5,6}
myset3={3,1}
print(myset1.difference(myset2,myset3))

# 7) elements present in every set
sets=[{1,2,3,4},{2,3,4,5},{2,3,6,7}]
def common_elements(sets):
    result=set[0]
    for i in sets[1:]:
        result=result.intersection(i)
    return result
print(common_elements(sets))




