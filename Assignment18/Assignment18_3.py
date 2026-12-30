from functools import reduce
def MinNum(No1,No2):

    
    return  min(No1,No2)

def main():

    Data = []

    Size = int(input("Enter Number of elements you insert :"))
    print("Enter The Elements:")
    for i in range(0,Size):
        No=int(input())
        Data.append(No)

    print("your List is:",Data)

    RData=reduce(min,Data)
    print("Min Number Of List is : ",RData)

if __name__=="__main__":
    main()