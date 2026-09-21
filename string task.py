#1 count vowels in a string
# word=input("enter a word:")
# vowels="aeiouAEIOU"
# count=0
# for i in word:
#     if i in vowels:
#         count +=1
# print("numbers of vowels:",count)

# 2 reverse a String
# name=input("enter your name:")
# reverse=""
# for i in name:
#     reverse=i+reverse
# print(reverse)

# 3 check a palindrome string
# text=input("enter a text:")
# reverse=""
# for i in text:
#     reverse=i+reverse
# if text==reverse:
#     print("palindrome")
# else:
#     print("not palindrome")

# 4 count uppercase and lowercase letter
# things=input("enter a word:")
# upper=0
# lower=0
# for i in things:
#     if i.isupper():
#         upper+=1
#     elif i.islower():
#         lower+=1
# print("Number of upper casae:",upper)
# print("Number of lower case:",lower)

# 5 Remove all spaces from a string
# a="python is easy"
# result=""
# for i in a:
#     if i!=" ":
#      result=result+i
# print(result)

# 6 find character freguency
# fruit="apple"
# for i in fruit:
#     count=0
#     for j in fruit:
#         if i==j:
#             count+=1
#     print(i,"=",count)
    
# 7 count the number of digit
# name="madhu023"
# count=0
# for i in name:
#     if i.isdigit():
#         count+=1
# print(count)

# 8 check the alphabetic characters
# city="Tindivanam"
# count=0
# for i in city:
#     if("a"<=i<="z") or ("A"<=i<="Z"):
#         count+=1
# if count==len(city):
#         print("string contains only alphabetic character")
# else:
#         print("string contains non alphabetic character")
        
# 9 lowercase to uppercase(ASCII)
# name="madhu"
# result=""
# for i in name:
#         if'a'<=i<='z':
#                 result=result+ chr(ord(i)-32)
# print(result)    

# 10 print even index number
# text="python"
# for i in range(len(text)):
#         if i %2==0:
#                 print(text[i])
                
# 11 count a number of words in a string
# text="i love india"
# count=0
# for i in text:
#         if i ==" ":
#                 count+=1
# print(count+1)

# 12 replace all vowels in a string
# name="madhu"
# vowels="aeiouAEIOU"
# for i in vowels:
#         name=name.replace(i,"*" )
# print(name)

# 13 longest word in a sentence
# text="python is easy"
# words=text.split()
# longest=""
# for i in words:
#         if len(i)>len(longest):
#                 longest=i
# print(longest)

# 14 program to check two strings are anagrams
# word1="silent"
# word2="listen"
# count=0
# for i in word1:
#     if i in word2:
#                 count+=1
# if count==len(word1):
#     print("anagrams")
# else:
#     print("not anagrams")
        
# 15 count special characters
# text="m@dhu05#"
# count=0
# for i in text:
#         if not (i.isalpha()or i.isdigit()or i==""):
#                 count+=1
# print(count)

# 16 print each character multiple times
# name="madhu"
# n=2
# result=""
# for i in name:
#        result=result+(i*n) 
# print(result)

# 17 remove duplicate characters
# name="Narmadha"
# result=""
# for i in name:
#        if i not in result:
#         result=result+i
# print(result)

# # 18 count consonants in a string
# name="madhu"
# count=0
# for i in name:
#         if i.isalpha() and i.lower()not in "aeiou":
#                 count+=1
# print(count)

# 19 capitalize the first letter
# course="python"
# result=""
# for i in range(len(course)):
#         if i==0 and "a" <=course[i]<="z":
#                 result=result+chr(ord(course[i])-32)
#         else:
#                 result=result+course[i]
# print(result)

# 20 print characters until a vowel
name="madhu"
vowel=False
for i in name:
        if vowel==False:
                if i=='a'or i=='e'or i=='i' or i=='o' or i=='u' or i=='A' or  i=='E' or i=='I' or i=='O' or i=='U':
                        vowel=True
                else:
                        print(i,end="")