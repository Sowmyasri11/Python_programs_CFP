def is_leap_year(year):
    if not (1000 <= year <= 9999):
        print("Year must be 4 digits.")
        return False
    return year % 4==0 and (year % 100 !=0 or year % 400 ==0)

if __name__=="__main__":
    year=int(input("Enter year: "))
    if is_leap_year(year):
        print(f"{year} is a leap year.")
    else:
        print(f"{year} is not a leap year.")