Len =lambda No:(len(No)>=5)


def main():
    Data = []

    size = int(input("Enter NUmber of element u want"))

    print("Enter the Elements")

    for no in range(size):
        no = (input())

        Data.append(no)

    print("given list of element Are :",Data)

    FData=list(filter(Len,Data))

    if(Len==True):
        print(FData)
    


if __name__=="__main__":
    main()