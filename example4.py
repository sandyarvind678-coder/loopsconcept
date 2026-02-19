user1=int(input("enter student no."))
user2=int(input("enter student no."))
operations=(input("enter operation no."))
if operations=="add":
    print("addition",user1 + user2)
elif operations=="subtract":
    print("subtraction",user1 - user2)
elif operations=="multiply":
    print("multiplication",user1 * user2)
elif operations=="divide":
    print("division",user1 / user2)
else:
    print("Invalid operation")