Square = lambda X:(X*X)*X
def main():

    num = int(input("Enter number"))
    Result = Square(num)

    print("Qube is:",Result)



if __name__=="__main__":
    main()