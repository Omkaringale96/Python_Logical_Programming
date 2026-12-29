from functools import reduce
maxima= lambda A,B:max(A,B)
        
def main():
    Data = []

    size = int(input("Enter NUmber of element u want"))

    print("Enter the Elements")

    for no in range(size):
        no = int(input())

        Data.append(no)

    print("given list of element Are :",Data)

    RData=reduce(maxima,Data)

    print(" maximum Elements of list:",RData)


if __name__=="__main__":
    main()