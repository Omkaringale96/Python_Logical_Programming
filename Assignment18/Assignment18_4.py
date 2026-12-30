from functools import reduce
def Search(No,num):
    count =0
    for i in No:
        if(i==num):
            count=count+1
    return count

def main():

    Data = []

    Size = int(input("Enter Number of elements you insert :"))
    print("Enter The Elements:")
    for i in range(0,Size):
        No=int(input())
        Data.append(No)

    Val=int(input("Enter Element you want to Search:"))

    print("your List is:",Data)
    print("Your Search Element is:",Val)

    
    RData=Search(Data,Val)
    print("Number Of Frequancy is : ",RData)

if __name__=="__main__":
    main()