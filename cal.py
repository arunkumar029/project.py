print("your choice")
print("For Addition Enter:- sum")
print("For Subtraction Enter:- sub")
print("For Multiplication Enter:- mult ")
print("For Division Enter:- div")

ch=input("enter your choice:- ")

if ch=="sum":
    a= int(input("enter a:- "))
    b= int(input("enter b:- "))
    c=a+b 

elif ch=="sub":
    a= int(input("enter a:- "))
    b= int(input("enter b:- "))
    c=a-b

elif ch=="mult":
    a= int(input("enter a:- "))
    b= int(input("enter b:- "))
    c=a*b

elif ch=="div":
    a= int(input("enter a:- "))
    b= int(input("enter b:- "))
    c=a/b
    
print(c)
