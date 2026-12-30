def ChekNum(No):
    if(No%2==0):
        return True
    else:
        return False
def main():

    Num = int(input("Enter Number :"))

    Result =ChekNum(Num)

    if(Result==True):
        print("Even Number")
    else:
        print("Odd Number")

if __name__=="__main__":
    main()