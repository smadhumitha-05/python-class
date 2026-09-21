from pymongo import MongoClient
from pymongo.errors import DuplicateKeyError
from bson import ObjectId

client=MongoClient("mongodb+srv://Madhumitha:madhu123@cluster0.e7embqe.mongodb.net/?appName=Cluster0")
database=client["Hospital_Management"]
patient_collection=database["patient"]
doctor_collection=database["doctor"]

# ===================PATIENT COLLECTION===================

# TASK 1 - Add a New Patient
patient_collection.drop_indexes()
patient_collection.create_index("PatientID",unique=True)
def add_patient():
    try:
        PatientID=input("Enter Patient ID:")
        PatientName=input("Enter Patient Name:")
        Age=input("Enter patient age:")
        Gender=input("Enter Patient Gender:")
        PhoneNumber=input("Enter Phone Number:")
        Address=input("Enter patient address:")
        Disease=input("Enter Disease/Health Issue:")

        if not PatientID:
            print("Patient ID cannot be empty")
            return
        if not PatientName:
            print("Patient Name cannot be empty")
            return
        if not Age:
            print("Age cannot be empty")
            return
        if not Gender:
            print("Gender cannot be empty")
            return
        if not PhoneNumber:
            print("Phone Number cannot be empty")
            return
        if not Address:
            print("Address cannot be empty")
            return
        if not Disease:
            print("Disease cannot be empty")
    
        patient_data={
            "PatientID":PatientID,
            "PatientName":PatientName,
            "Age":int(Age),
            "Gender":Gender,
            "PhoneNumber":PhoneNumber,
            "Address":Address,
            "Disease":Disease
        }
        patient_collection.insert_one(patient_data)
        print("Patient added successfully")
    except DuplicateKeyError:
        print("Patient ID already exists")
    except ValueError:
        print("Age must be a number")
    except Exception as e:
        print("Error:",e)
        

# TASK 2 - View All Patients
def getallpatients():
    patient=patient_collection.find()
    count=1
    for i in patient:
        print("Patient",count)
        print("_id:",i["_id"])
        print("PatientID:",i["PatientID"])
        print("PatientName:",i["PatientName"])
        print("Age:",i["Age"])
        print("Gender:",i["Gender"])
        print("PhoneNumber:",i["PhoneNumber"])
        print("Address:",i["Address"])
        print("Disease:",i["Disease"])
        print("-----------------------------")
        count+=1

# TASK 3 - Search patient by using patient ID
def getspecificPatient():
    try:
        Patient_ID=input("Enter PatientID (ObjectID):")
        specificPatient=patient_collection.find_one({"_id":ObjectId(Patient_ID)})
        if specificPatient:
            print("\nPatient Details")

            print("_id:",specificPatient["_id"])
            print("PatientID:",specificPatient["PatientID"])
            print("PatientName:",specificPatient["PatientName"])
            print("Age:",specificPatient["Age"])
            print("Gender:",specificPatient["Gender"])
            print("PhoneNumber:",specificPatient["PhoneNumber"])
            print("Address:",specificPatient["Address"])
            print("Disease:",specificPatient["Disease"])
            print("--------------------------------------------")

        else:
            print("Patient not found")

    except Exception as e:
        print("Error:",e)

# TASK 4 - Update Patient Details
def update_patient():
    try:
        Patient_ID=input("Enter PatientID (ObjectID):")
        Patient=patient_collection.find_one({"_id":ObjectId(Patient_ID)})

        if not Patient:
            print("Patient not found")
            return
        
        PatientID=input("Enter Patient ID to update:")
        PatientName=input("Enter Patient Name to update:")
        Age=input("Enter Patient Age to update:")
        Gender=input("Enter Patient Gender:")
        PhoneNumber=input("Enter Patient Phone Number:")
        Address=input("Enter Patient Address:")
        Disease=input("Enter patient Disease/Health Issue:")

        update_data={}
        if PatientID:
            update_data["PatientName"]=PatientID
        if PatientName:
            update_data["PatientName"]=PatientName
        if Age:
            update_data["Age"]=int(Age)
        if Gender:
            update_data["Gender"]=Gender
        if PhoneNumber:
            update_data["PhoneNumber"]=PhoneNumber
        if Address:
            update_data["Address"]=Address
        if Disease:
            update_data["Disease"]=Disease

        if update_data:
            patient_collection.update_one(
                {"_id":ObjectId(Patient_ID)},
                {"$set":update_data}
            ) 

            print("Patient updated successfully✅")
        else:
            print("No changes made")
    except DuplicateKeyError:
        print("Patient ID already exists")
    except ValueError:
        print("Age must be a number⚠️")
    except Exception as e:
        print("Error:",e)

# TASK 5 - Delete patient record
def deletepatient_data():
    try:
        Patient_ID=input("Enter a PatientID (ObjectID):")
        patientrecord=patient_collection.find_one_and_delete({"_id":ObjectId(Patient_ID)})

        if patientrecord:
            print("Patient record deleted successfully🗑️")
        else:
            print("Patient not found❌")
    except Exception as e:
        print("Error:",e)


# ==============================DOCTOR COLLECTION===============================


# TASK 6 - Add a new doctor
doctor_collection.create_index("DoctorID",unique=True)
def add_doctor():
    try:
        DoctorID=input("Enter Doctor ID:")
        DoctorName=input("Enter Doctor Name:")
        Specialization=input("Enter Specialization:")
        PhoneNumber=input("Enter Doctor PhoneNumber:")
        Consultation=input("Enter Consultation Fee:")

        if not DoctorID:
            print("Doctor ID cannot be empty")
            return
        if not DoctorName:
            print("Doctor Name cannot be empty")
            return
        if not Specialization:
            print("Specialization cannot be empty")
            return
        if not PhoneNumber:
            print("Phone Number cannot be empty")
            return
        if not Consultation:
            print("Consultation Fee cannot be empty")
            return

        Doctor={
            "DoctorID":DoctorID,
            "DoctorName":DoctorName,
            "Specialization":Specialization,
            "PhoneNumber":PhoneNumber,
            "Consultation":float(Consultation)
        }

        doctor_collection.insert_one(Doctor)
        print("Doctor added successfully")

    except DuplicateKeyError:
        print("Doctor ID already exists")
    except ValueError:
        print("Consultation Fee must be a number")
    except Exception as e:
        print("Error:",e)



# TASK 7 - View all doctors
def getalldoctors():
    Doctor=doctor_collection.find()
    count=1
    for i in Doctor:
        print("Doctor 🩺",count)
        print("_id:",i["_id"])
        print("DoctorID:",i["DoctorID"])
        print("DoctorName:",i["DoctorName"])
        print("Specialization:",i["Specialization"])
        print("PhoneNumber:",i["PhoneNumber"])
        print("Consulation:",i["Consultation"])
        print("-----------------------------")
        count+=1


# TASK 8 - Search doctor by Doctor ID
def getspecificDoctor():
    try:
        Doctor_ID=input("Enter DoctorID (ObjectID):")
        specificDoctor=doctor_collection.find_one({"_id":ObjectId(Doctor_ID)})
        if specificDoctor:
            print("\nDoctor Details 🩺")

            print("_id:",specificDoctor["_id"])
            print("DoctorID:",specificDoctor["DoctorID"])
            print("DoctorName:",specificDoctor["DoctorName"])
            print("Specialization:",specificDoctor["Specialization"])
            print("PhoneNumber:",specificDoctor["PhoneNumber"])
            print("Consultation:",specificDoctor["Consultation"])
            print("--------------------------------------------")

        else:
            print("Doctor not found❌")

    except Exception as e:
        print("Error:",e)


# TASK - 9 Update Doctor Details
def update_doctor():
    try:
        Doctor_ID=input("Enter DoctorID (ObjectID):")
        Doctor=doctor_collection.find_one({"_id":ObjectId(Doctor_ID)})

        if not Doctor:
            print("Doctor not found❌")
            return
        
        DoctorID=input("Enter Doctor ID to update:")
        DoctorName=input("Enter Doctor Name to update:")
        Specialization=input("Enter Specialization to update:")
        PhoneNumber=input("Enter New Phone Number:")
        Consultation=input("Enter Consultation Fee:")
        update_data={}
        if DoctorID:
            update_data["DoctorID"]=DoctorID
        if DoctorName:
            update_data["DoctorName"]=DoctorName
        if Specialization:
            update_data["Specialization"]=Specialization
        if PhoneNumber:
            update_data["PhoneNumber"]=PhoneNumber
        if Consultation:
            update_data["Consultation"]=Consultation

        if update_data:
            doctor_collection.update_one(
                {"_id":ObjectId(Doctor_ID)},
                {"$set":update_data}
            ) 

            print("Doctor updated successfully✅")
        else:
            print("No changes made")
    
    except DuplicateKeyError:
        print("Doctor ID already exists")
    except ValueError:
        print("Consultation Fee must be a number⚠️")
    except Exception as e:
        print("Error:",e)


# TASK 10 - Delete Doctor record
def delete_doctorrecord():
    try:
        Doctor_ID=input("Enter a DoctorID (Object ID):")
        Doctorrecord=doctor_collection.find_one_and_delete({"_id":ObjectId(Doctor_ID)})

        if Doctorrecord:
            print("Doctor record deleted successfully🗑️")
        else:
            print("Doctor record not found❌")
    except Exception as e:
        print("Error:",e)


# =================================PATIENT MENU=============================
def patient_menu():
    while True:
        print("\n-------------PATIENT MANAGEMENT---------------")
        print("1. Add Patient")
        print("2. View All Patients")
        print("3. Search Patient")
        print("4. Update Patient")
        print("5. Delete Patient")
        print("6. Back to Main Menu")

        choice=input("Enter your choice:")
        if choice=="1":
            add_patient()
        elif choice=="2":
            getallpatients()
        elif choice=="3":
            getspecificPatient()
        elif choice=="4":
            update_patient()
        elif choice=="5":
            deletepatient_data()
        elif choice=="6":
            break
        else:
            print("Invalid choice❌")


#=========================DOCTOR MENU======================

def doctor_menu():
    while True:
        print("\n----------DOCTOR MANAGEMENT 🩺---------------")
        print("1. Add Doctor")
        print("2. View All Doctors")
        print("3. Search Doctor")
        print("4. Update Doctor")
        print("5. Delete Doctor")
        print("6. Back to Main Menu")

        choice=input("Enter your choice:")
        if choice=="1":
            add_doctor()
        elif choice=="2":
            getalldoctors()
        elif choice=="3":
            getspecificDoctor()
        elif choice=="4":
            update_doctor()
        elif choice=="5":
            delete_doctorrecord()
        elif choice=="6":
            break
        else:
            print("Invalid choice❌")

# ==========================MAIN MENU=========================

while True:
    print("\n--------WELCOME TO HOSPITAL MANAGEMENT SYSTEM 🏥--------")
    print("1. Patient Management")
    print("2. Doctor Management")
    print("3. Exit")

    choice=input("Please select an option:")
    if choice=="1":
        patient_menu()
    elif choice=="2":
        doctor_menu()
    elif choice=="3":
        print("Thank you for using Hospital Management System🤗")
        break
    else:
        print("Invalid option. Please try again.❌")