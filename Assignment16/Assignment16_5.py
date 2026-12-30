def Marvell(NO):

    for i in range(NO,1,-1):
        print(i)

    return 1
def main():

    Num = int(input("Enter Number"))
    
    Result = Marvell(Num)

    print(Result)

if __name__=="__main__":
    main()