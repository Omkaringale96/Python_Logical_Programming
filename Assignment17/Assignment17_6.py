def patern(No):
    for i in range(1,No+1):
            for j in range(No+1,i,-1):
                print("*",end="")
            print()

def main():

   Num = int (input("Enter Number:")) 

   Result= patern(Num)

   
   
if __name__=="__main__":
    main()