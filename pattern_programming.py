# pattern
# n=int(input("enter a value:"))
# for i in range(n):
#     print("*" * n)
    
# right angled triangle
# n=int(input("enter a value:"))
# for i in range(1,n+1):
#     print("*" * i)

# reversed triangle
# n=int(input("enter a value:"))
# for i in range(5,0,-1):
#     print("*" * i)

# 1 right triangle pattern
# rows=5
# for i in range(1,rows+1):
#     for j in range(i):
#         print("*",end="")
#     print()
    
# # 2 inverted right angled triangle
# rows=5
# for i in range(rows,0,-1):
#     for j in range(i):
#         print("*",end="")
#     print()

# 3 pyramid star
rows=5
# for i in range(1,rows+1):
#     for j in range(rows-i):
#         print(" ",end=" ")
#     for k in range(2*i-1):
#         print("*",end=" ")
#     print()  
    
# 4 inverted pyramid star pattern
# row=5
# for i in range(row,0,-1):
#     for j in range(row-i):
#         print(" ",end=" ")
#     for k in range(2*i-1):
#         print("*",end=" ")
#     print()
    
# 5 hollow pyramid star pattern
# row=5
# for i in range(1,row+1):
#     for j in range(row-i):
#         print(" ",end=" ")
#     for k in range(2*i-1):
#         if k==0 or k==2*i-2 or i==row:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
    
# 6 square star pattern
# rows=5
# for i in range(rows):
#     for j in range(rows):
#         print("*",end=" ")
#     print()

# heart pattern
n=6
for i in range(n//2, n, 2):
    for j in range(1,  n-i ,2):
        print(" ", end=" ")
    for j in range(1, i+1, 1):
        print("*", end=" ")
    for j in range(1, n-i+1, 1):
        print(" ",end=" ")
    for j in range(1, i+1, 1):
        print("*", end=" ")
    print()
    
for i in range(n,0, -1):
    for j in range(i, n, 1):
        print(" ", end=" ")
    for j in range(1, i*2, 1):
        print("*", end=" ") 
    print()