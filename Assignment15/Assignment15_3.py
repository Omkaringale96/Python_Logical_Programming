Odd=lambda No:(No%2==1)
        

   
        


def main():
    Data = []

    size = int(input("Enter NUmber of element u want"))

    print("Enter the Elements")

    for no in range(size):
        no = int(input())

        Data.append(no)

    print("given list of element Are :",Data)

    FData=list(filter(Odd,Data))

    print("Elements After filter:",FData)


if __name__=="__main__":
    main()