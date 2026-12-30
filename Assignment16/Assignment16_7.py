def Check(num):

    if(num%5==0):
        print ("True")

    else:
        print("False")

    

    
    
def main():

    No1 = int(input("Enter  NUmber:"))
    

    Result =Check(No1)

    print(Result)

    

if __name__=="__main__":
    main()