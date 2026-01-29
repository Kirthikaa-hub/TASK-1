try:
    a=10/0
except TypeError as e:
    print("arithmetic error")
else:
    print("no error")
finally:
    print("excuted successfully")