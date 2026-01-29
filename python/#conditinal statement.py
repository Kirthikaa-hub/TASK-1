#conditinal statement
#if
a = int(input())
if a%2==0:
    print("even")
    
#if-else
a = int(input())
if a%2==0:
    print("even")
else:
    print("odd")

#if-elif-else
a = int(input())
if a==1:
    print("1 choco")
elif a==2:
    print("2 choco")
else:
    print("odd")

#nested_if
a = int(input())
if a>0:
    if a%2==0:
        print("even")
    else:
        print("odd")
else:
    print("negative")
