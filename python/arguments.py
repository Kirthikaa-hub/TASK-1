#default argument
def greet(name,age=18):
    print(f"name of the person is {name}")
    print(f"age of the person is {age}")
greet('kirthi')

#keyword argument
def greet1(name,age):
    print(f"name of the person is {name}")
    print(f"age of the person is {age}")
greet1(name='kirthi',age=18)

#positional argument
def greet2(name,age):
    print(f"name of the person is {name}")
    print(f"age of the person is {age}")
greet1('kirthi',18)

#arbitary argument--
#1)arbitary
def greet3(*args):
    print(sum(args))
greet3(10,20,30)
#2)keyword arbitary
def greet4(**args):
    for key,value in args.items():
        print(f"{key}:{value}")
greet1(name='kirthi',age=18)
