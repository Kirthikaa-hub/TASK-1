from calculator import *
print("select any one option")
print("addition of two numbers")
print("subraction of two numbers")
print("multiplication of two numbers")
print("division  of two numbers")
print("modulo_division of two numbers")
print("floor_division of two numbers")
print("square of two numbers")

choice = int(input("enter the choice"))
a = int(input("enter a number"))
b = int(input("1enter a number"))

if choice==1:
    print(addition(a,b))
elif choice==2:
    print(subraction(a,b))
elif choice==3:
    print(multiplication(a,b))
elif choice==4:
    print(quotient(a,b))
elif choice==5:
    print(modulo(a,b))
elif choice==6:
    print(floor(a,b))
elif choice==7:
    print(square(a))
else:
    print("invalid choice")



