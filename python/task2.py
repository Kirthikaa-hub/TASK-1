students_name = ["kirthikaa lakshmanan","karthiyan lakshmanan","pranitha kumaravel"]
marks =(90,80,70)
sub = {"maths","tamil","english"}
data = {}
for i in range(len(students_name)):
    n = students_name[i]
    p = n.index(" ")
    sname = n[:p]
    sname = sname[0].upper() + sname[1:]
    f = n[p+1].upper()
    m = marks[i]
    if m>=80:
        g="A"
    elif m>=60:
        g="B"
    else:
        g="c"
    data[sname+" "+f+"."] = g
print("subjects",sub)
print("res:")
for k in data:
    print(k,":",data[k])