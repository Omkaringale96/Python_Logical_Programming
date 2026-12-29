EvenNum = lambda  X:(X%2 ==0)

def main():
    Data = []

    size = int(input("Enter the number of elements you want"))

    print("Enter elements;")

    for no in range(size):
        no = int(input())

        Data.append(no)
    print(Data) 



    MData=list(filter(EvenNum,Data))

    print("list of even Num:",MData)

    print("number of elements are:",len(MData))
   
     

    

if __name__=="__main__":
    main()