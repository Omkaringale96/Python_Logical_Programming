def Check(num):

    if(num>=0):
        return True
    
def main():

    No1 = int(input("Enter  NUmber:"))
    

    Result =Check(No1)

    if(Result==True):
        print("Positive Num")

    else:
        print("Negative Num")
    

if __name__=="__main__":
    main()