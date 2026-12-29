Square = lambda A:((A%5==0)== True)
def main():

    num1 = int(input("Enter first number:"))
    
    Result = Square(num1)

    print(" num is Odd:",Result)



if __name__=="__main__":
    main()
    