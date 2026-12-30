def lenth(NO):
    Count =0
    while(NO>0):
        NO =NO//10
        Count+= 1
    return Count

def main():
    num = int (input("Enter Number:"))

    Result = lenth(num)

    print("Total Number of digits Are:",Result)

if __name__=="__main__":
    main()