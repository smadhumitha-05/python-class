# 1 sum of digits
number=int(input())
sum=0
for i in str(number):
    sum+=int(i)
print(sum)

# 2 count even numbers
number=[1,2,3,4,5,6]
count=0
for i in number:
    if i%2==0:
        count+=1
print(count)

# 3 reverse words
text=input()
words=text.split()
for i in words[::-1]:
    print(i,end=" ")
    
 # 4 find maximum difference
number=[4,7,3,9,1]
result=max(number)- min(number)
print(result)

 # 5 remove consecutive duplicates
text=input()
result=""
for i in text:
    if result=="" or i!=result[-1]:
        result+=i
print(result)

 # 6 count occurrences
numbers=[1,2,2,3,2,4]
print(numbers.count(2))

 # 7 longest word
sentence=input()
word=sentence.split()
longest=""
for i in word:
    if len(i)>len(longest):
        longest=i
print(longest)

 # 8 rotate the string
text=input()
word=text[-1]+text[:-1]
print(word)