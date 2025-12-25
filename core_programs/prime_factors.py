def prime_factors(number):
    factors=[]
    n=number
    i=2
    while i*i<= n:
        while n%i==0:
            factors.append(i)
            n//=i
        i+=1
    if n>1:
        factors.append(n)
    return factors

if __name__=="__main__":
    
    num=int(input("Enter a number to find its prime factors:"))
    result=prime_factors(num)
    print(f"Prime factors of {num} are: {result}")