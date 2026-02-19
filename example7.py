subject1=int(input("enter your subject"))
subject2=int(input("enter your subject"))
subject3=int(input("enter your subject"))
subject4=int(input("enter your subject"))
subject5=int(input("enter your subject"))
if subject1>35 and subject2>35 and subject3>35 and subject4>35 and subject5>35:
    totalmarks= subject1+subject2+subject3+subject4+subject5
    print("your total marks is",totalmarks/5)
else:
    print("Required additional class")