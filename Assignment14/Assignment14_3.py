Square = lambda A,B:max(A,B)
def main():

    num1 = int(input("Enter first number:"))
    num2 = int(input("Enter second number:"))
    Result = Square(num1,num2)

    print("Max num is:",Result)



if __name__=="__main__":
    main()