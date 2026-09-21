# Nested if
db_name="madhu"
db_pass="1234"
username=input("enter a username:")
password=input("enter a password:")
if username and password !="":
    if username==db_name:
        if password==db_pass:
            print("login successfully")
        else:
            print("wrong password")
    else:
        print("wrong username")
else:
    print("username and password is empty")
            
    