Num = lambda  X:(X%3 ==0 and X%5==0)

def main():
    Data = []

    size = int(input("Enter the number of elements you want"))

    print("Enter elements;")

    for no in range(size):
        no = int(input())

        Data.append(no)
    print(Data) 



    MData=list(filter(Num,Data))

    print("list of Num div by 3 and 5:",MData)

    print(" total count number div by 3 and 5 are:",len(MData))
   
     

    

if __name__=="__main__":
    main()