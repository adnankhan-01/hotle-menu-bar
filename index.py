print("wellcome to my \n HOTTLE")
print( "\nstart menu list and ouder now")
var = [[1,"burger",120],[2,"fries",80],]
for saman in var:
    print(saman[0],saman[1])
slect = input("enter your order ")
quinty = input("enter your quinty ")
if slect == "1":
    print(f"burger is {var[0][2]} rs")
    print(f"your total bill is {var[0][2]*int(quinty)} rs")
elif slect == "2":
    print(f"fries is {var[1][2]} rs")
    print(f"your total bill is {var[1][2]*int(quinty)} rs")
