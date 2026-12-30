def lenth(NO):
    
    Sum=0

    while(NO>0):
        sum =NO%10

        Sum=Sum+sum

        NO=NO//10
        
    return Sum

def main():
    num = int (input("Enter Number:"))

    Result = lenth(num)

    print("Total Addition of digits Are:",Result)

if __name__=="__main__":
    main()