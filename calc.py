print("-----------Calculator---------")
print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")
print("5.Exponent")
print("6.Floor Division")

x=int(input("Enter Your Choice:"))

a=int(input("Enter First Digit:"))
b=int(input("Enter Second Digit"))

if x=="1":
    print("Addition")
    print(a+b,"is your result")

elif x=="2":
    print("Subtraction")
    print(a-b,"is your result")

elif x=="3":
    print("Multiplication")
    print(a*b,"is your result")

elif x=="4":
    print("Division")
    print(a/b,"is your result")

elif x=="5":
    print("Exponent")
    f=input("Enter a^b or b^a:")
    if f=="a^b":
        print(a^b,"is your result")
        
    else:
        print(b^a,"is your result")

elif x=="6":
    print("Floor Division")
    print(a//b,"is your resut")

else:
    print("Enter Valid Choice!")