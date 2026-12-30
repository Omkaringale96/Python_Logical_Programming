from functools import reduce
def MaxNum(No1,No2):

    
    return  max(No1,No2)

def main():

    Data = []

    Size = int(input("Enter Number of elements you insert :"))
    print("Enter The Elements:")
    for i in range(0,Size):
        No=int(input())
        Data.append(No)

    print("your List is:",Data)

    RData=reduce(MaxNum,Data)
    print("Max Number Of List is : ",RData)

if __name__=="__main__":
    main()