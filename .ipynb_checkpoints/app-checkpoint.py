a= int(input("enter the number"))
b= int(input("enter second number"))

opearation = input("enter the opearations")
match opearation:
    case "add":
        print(a+b)
    case "sub":
        print(a-b)
    case "multiply":
        print(a*b)
    case "divide":
        print(a/b)


