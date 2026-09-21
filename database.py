from pymongo import MongoClient
from bson import ObjectId
mongourl=MongoClient("mongodb+srv://Madhumitha:madhu123@cluster0.e7embqe.mongodb.net/?appName=Cluster0")
mydatabase=mongourl["madhu-project"]
mycollection=mydatabase["register"]

# 1) single userdata 
# userData={
#     "name":"madhu",
#     "age":20,
#     "moblie":9003388974,
#     "address":"no:23,sanjeevirayan pettai,Tindivanam",
#     "isactive":True
# }

# def createUser(user):
#     data=mycollection.insert_one(user)
#     print("Data created successfully...")
# createUser(userData)

# 2) many user data
studentsData=[
    {
        "name":"madhu",
        "age":20,
        "mobile":9003388974,
        "address":"no:23,sangeevirayan pettai,tindivanam"
    },
    {
        "name":"jemi",
        "age":19,
        "moblie":9035578555,
        "address":"no:12,st street road,tindivanam"
    },
    {
        "name":"karthika",
        "age":21,
        "mobile":9858534545,
        "address":"no:21,kovil street,tindivanam"
    }
]

def createmultipledata(Data):
    data=mycollection.insert_many(Data)
    print("data created successfully...")
# createmultipledata(studentsData)

# 3) get all user data
def getalluserData():
    userdata=mycollection.find()
    for i in userdata:
        print(i)
# getalluserData()

# 4) get specific user data
def getspecificuserData(userID):
    print(userID)
    singleUser=mycollection.find_one({"_id":ObjectId(userID)})
    print(singleUser)
# getspecificuserData('6aa25394603ba24fc3a42d3d')

# 5) delete user data
def deleteuserData(userId):
    userrecord=mycollection.find_one_and_delete({"_id":ObjectId(userId)})
    print("user data deleted successfully")
# deleteuserData('6aa39c4892b8fb4730f40086')

# 6) update userdata
def updateuserData(userId):
    updatedata=mycollection.find_one_and_update(
        {"_id":ObjectId(userId)},
        {
            "$set":{
                "name":"Madhumitha",
                "age":21
            }
        }    
    )
    print("updated user data successfully",updatedata)
# updateuserData('6aa39c4892b8fb4730f40084')

# 7) update userdata with user input
# updateName=input("Enter a name to update:")
# updateage=input("Enter your age to update:")
# updatenumber=input("Enter your mobile number to update:")
# def updateuserdata(userid):
#     updatedData=mycollection.find_one_and_update(
#         {"_id":ObjectId(userid)},
#         {
#             "$set":{
#                 "name":updateName,
#                 "age":updateage,
#                 "mobile":updatenumber
#             }
#         }
#     )
#     print("User data updated successfully")
#     print(updatedData)
# userId=input("enter user ID:")
# updateuserdata(userId)




