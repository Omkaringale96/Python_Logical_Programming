def prime(No):
    if(No<=1):
        print("Not Prime")
    else:
        for i in range(2,int(No**0.5)+1):
            if(No%i==0):
                print("Not Prime")
                break
        else:
            print("Prime Number")

def main():
    num = int(input("enter number :"))

    Result = prime(num)

   

if __name__=="__main__":
    main()