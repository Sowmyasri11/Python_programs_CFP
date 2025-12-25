def nth_harmonic_number(n):
    if n==0:
        print("N must not be 0.")
        return 0.0
    
    total=0.0
    for i in range(1,n+1):
        total+=1/i
    return total

if __name__=="__main__":
    n_str=input("Enter N (non-zero positive integer):")
    n=int(n_str)

    if n<0:
        print("please enter a positive integer.")
    else:
        result=nth_harmonic_number(n)
        print(f"The {n}th harmonic number is: {result}")    