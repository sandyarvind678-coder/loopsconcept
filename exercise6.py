name=input("enter your name")
age=int(input("enter your age"))
salary=int(input("enter your salary"))
loanamount=int(input("enter your loan amount"))
emiperiod=int(input("enter your emi period"))
pinnumber=int(input("enter your pin number"))

if age<=30  and loanamount<3500000 and emiperiod<60 and pinnumber==3212>3:
    print("you are eligible for loan")
else:
    print("you are not eligible for loan")