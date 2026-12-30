
def Factorial(No):
    fact =1
    for i in range(1,No):
        fact=fact+(i*fact)

    return fact

def main():

    num = int (input("Enter Factorial you want:"))

    Result = Factorial(num)

    print("Factorial is:",Result)

if __name__=="__main__":
    main()