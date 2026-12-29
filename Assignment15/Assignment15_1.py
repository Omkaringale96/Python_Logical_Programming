Square = lambda no:list(map(lambda X:X*X,no))

def main():
    MData = []

    size = int(input("Enter the number of elements you want"))

    print("Enter elements;")

    for no in range(size):
        no = int(input())

        MData.append(no)

    Result = Square(MData)

    print("Square of these nums are",Result)
     

    

if __name__=="__main__":
    main()