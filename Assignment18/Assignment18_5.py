

from functools import reduce
from MarvellousNum import *

def main():

    Data = []

    Size = int(input("Enter Number of elements you insert :"))
    print("Enter The Elements:")
    for i in range(0,Size):
        No=int(input())
        Data.append(No)

    
    print("your List is:",Data)
   


    FData= list(filter(ChkPrime,Data))
    print("Prime number are : ",FData)

    RData=reduce(SumPrime,FData)
    print("Addition of prime numbers in list is:",RData)

if __name__=="__main__":
    main()