# dictionary(dict)
# student={
#     "name":"madhu",
#     "age":20,
#     "course":"python"
# }
# print(student)

# # constructors in dictionary
# student=dict(name="madhu",age=20)
# print(student)

# # Aeccessing 
# # Method 1
# print(student["course"])
# # Method 2 
# print(student.get("age"))

# # Modify
# # adding
# student["city"]="tindivanam"
# print(student)
# # changing
# student["age"]=21
# print(student)

# # methods of dictionary
# # 1 remove (del)
# del student["age"]
# print(student)

# # 2 pop()
# print(student.pop("name"))

# # looping items(),values,keys
# for i in student.values():
#     print(i)

# for i in student.keys():
#     print(i)
    
# for keys,values in student.items():
#     print(keys,values)
    
# multiple list in a dictionary
# studentsData=[
#     {
#         "name":"madhu",
#         "email":"madhus@gmail.com",
#         "mobile":9003388774,
#         "marks":[70,99,77,89,67]
#     },
#     {
#         "name":"jemi",
#         "email":"jemimal@gmail.com",
#         "mobile":8957875543,
#         "marks":[100,99,97,90,98]
#     },
#     {
#         "name":"karthika",
#         "email":"karthika@gmail.com",
#         "mobile":7589755447,
#         "marks":[56,90,48,89,95]
#     }
# ]
# result=[]
# for i in studentsData:
#     total=sum(i["marks"])
    
#     rank=1
#     for j in studentsData:
#         if total<sum(j["marks"]):
#             rank+=1
#     if total >=450:
#         feedback="Excellent"
#     elif total>=400:
#         feedback="very good"
#     elif total>=350:
#         feedback="good"
#     else:
#         feedback="need improvement"
        
#     result.append({
#         "name": i["name"],
#         "email": i["email"],
#         "mobile": i["mobile"],
#         "total": total,
#         "rank": rank,
#         "feedback": feedback
#     })
# print("[")
# for i in result:
#     print(i,",")
# print("]")

# sort students based on rank
studentsData=[
    {
        "name":"madhu",
        "email":"madhus@gmail.com",
        "age":20,
        "marks":[70,99,77,89,67]
    },
    {   
        "name":"narmadha",
        "email":"narmadha@gmail.com",
        "age":20,
        "marks":[75,45,35,67,56]
    },
    {
        "name":"sundharam",
        "email":"sundharam@gmail.com",
        "age":34,
        "marks":[75,34,63,53,25]
    },
    {
        "name":"sivagami",
        "email":"sivagami@gmail.com",
        "age":25,
        "marks":[58,76,78,97,89]
    },
    {
        "name":"jeeva",
        "email":"jeeva@gmail.com",
        "age":21,
        "marks":[54,87,87,89,78]
    },
    {
        "name":"jemi",
        "email":"jemimal@gmail.com",
        "age":21,
        "marks":[100,99,97,90,98]
    },
    {
        "name":"karthika",
        "email":"karthika@gmail.com",
        "age":22,
        "marks":[56,90,48,89,95]
    },
    {
        "name":"iswariya",
        "email":"iswariya@gmail.com",
        "age":20,
        "marks":[67,76,45,76,99]
    },
    {
        "name":"janani",
        "email":"janani@gmail.com",
        "age":21,
        "marks":[68,36,56,44,65]
    },
    {
        "name":"nithya",
        "email":"nithyasri@gmail.com",
        "age":23,
        "marks":[56,77,35,62,45]
    }
]
result=[]
for i in studentsData:
    total=sum(i["marks"])
    rank=1
    for j in studentsData:
        if total<sum(j["marks"]):
            rank+=1
    if total>=450:
        feedback="Excellent"
    elif total>=400:
        feedback="very good"
    elif total>=350:
        feedback="Good"
    else:
        feedback="Need improvement"
    
    result.append({
        "name":i["name"],
        "email":i["email"],
        "age":i["age"],
        "total":total,
        "rank":rank,
        "feedback":feedback
    })
        
sorted_result=[]
for rank in range(1,11):
     for i in result:
        if i["rank"]==rank:
             sorted_result.append(i)
                
print("[")
for i in sorted_result:
    print(i)
    print()
print("]")
          
          
          
          
          
          
          
          
          
          