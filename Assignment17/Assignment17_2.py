
def patern(NO):
    for i in range(1,NO+1):
            for j in range(1,NO+1):
                print("*",end="")
            print()

def main():

    num = int(input("Enter Number"))

    Result = patern(num)
   
   
if __name__=="__main__":
    main()