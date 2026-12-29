Square = lambda A,B,C:max(A,B,C)
def main():

    num1 = int(input("Enter first number:"))
    num2 = int(input("Enter second number:"))
    num3 = int(input("Enter second number:"))
    Result = Square(num1,num2,num3)

    print("Max num is:",Result)



if __name__=="__main__":
    main()