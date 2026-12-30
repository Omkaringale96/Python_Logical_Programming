def ChkPrime(No):
    
   
        if(No<2):
            return False
        
        for i in range(2,int(No**0.5)+1):
             if No%i==0:
                return False
                
        return True

def SumPrime(A,B):

    return A+B