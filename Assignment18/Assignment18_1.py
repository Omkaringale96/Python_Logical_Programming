from functools import reduce
def Addition(A,B):

    
    return A+B

def main():

    Data = []

    Size = int(input("Enter Number of elements you insert :"))
    print("Enter The Elements:")
    for i in range(0,Size):
        No=int(input())
        Data.append(No)

    print("your List is:",Data)

    RData=reduce(Addition,Data)
    print("Addition Of List is : ",RData)

if __name__=="__main__":
    main()