import ModuleAssignment17_1 as math
def main():

    No1 = int(input("Enter first Number"))
    No2 = int(input("Enter Second Number"))

    Add =math.Addition(No1,No2)
    print("Addition is :",Add)

    Sub=math.Substraction(No1,No2)
    print("Subtraction is:",Sub)

    Div = math.Divison(No1,No2)
    print("Division is:",Div)

    Mul=math.Multiplication(No1,No2)
    print("SubStraction is:",Mul)



if __name__=="__main__":
    main()