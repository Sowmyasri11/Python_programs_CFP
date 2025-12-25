import sys

def print_power_table(power_Value):
    if not 0 <= power_Value <31 :
        print("N must be 0 <=N <31.")
        return
    print("powers of 2: ")
    current_power=1
    for i in range(power_Value+1):
        print(f"2^{i}={current_power}")
        current_power*=2

if __name__=="__main__":
    n=int(input("Enter power value N (0 <=N <31):"))
    print_power_table(n)