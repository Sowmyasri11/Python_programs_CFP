def get_valid_username():
    while True:
        username=input("Enter username(min 3 characters):").strip()
        if len(username)>=3:
            return username
        print("Username must be at least 3 characters.")

if __name__=="__main__":
    user_name=get_valid_username()
    print(f"Hello {user_name}, How are you?")