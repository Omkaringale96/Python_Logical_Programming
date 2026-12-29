from functools import reduce
Add= lambda A,B:(A+B)
        
def main():
    Data = []

    size = int(input("Enter NUmber of element u want"))

    print("Enter the Elements")

    for no in range(size):
        no = int(input())

        Data.append(no)

    print("given list of element Are :",Data)

    MData=reduce(Add,Data)

    print("Elements of addition After filter:",MData)


if __name__=="__main__":
    main()