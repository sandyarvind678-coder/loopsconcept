name=input("enter your name")
age=int(input("enter your age"))
mobilenumber=int(input("enter your mobile number"))
address=input("enter your address")
location=input("enter your location")
percentage=int(input("enter your percentage"))

if location=="chennai" or percentage>80:
    print("User full details:",name,age,mobilenumber,address)
else:
    print("Only chennai peoples are allowing")