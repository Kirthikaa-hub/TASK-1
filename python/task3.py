a = int(input("enter a mark"))
if a>80:
    print("A grade")
elif a<80 and a>70:
    print("B grade")
elif a<70 and a>60:
    print("C grade")
else:
    print("F")
#----

user_name = input("enter user name")
password = int(input("enter password"))

if user_name=="admin":
    if user_name=="admin" and password==123:
        print("login successfully")
    else:
        print("invaild password")
else:
    print("invalid username")
#----

for i in range(1,5):
    if i==3:
        break
    else:
        print(i)
#----
for i in range(1,5):
    if i==3:
        continue
    else:
        print(i)
#----
def function_name(*args):
     return max(args)

print(function_name(1,2,3))
#----
with open(r"C:\Users\KirthikaaLakshmanan\Documents\python\dummy.py","r") as f:
    print(f.read())
#----
class Animal:
    def makesound(self):
        return "animanl makes sound"
class Cat(Animal):
    def makesound(self):
        return "cat sound like meow.."
p = Cat()
print(p.makesound())

