from datetime import datetime,date
# Task 1 days calculator
dob_input=input("enter your DOB(DD-MM-YYYY):")
dob=datetime.strptime(dob_input,"%d-%m-%Y").date()
today=date.today()
diff=today-dob
print("lived days",diff.days)

# Task 2 age calculator
dob_input=input("enter your DOB(DD-MM-YYYY):")
dob=datetime.strptime(dob_input,"%d-%m-%Y").date()
today=date.today()
age=today.year-dob.year-((today.month,today.day)<(dob.month,dob.day))
print("your age is:",age)