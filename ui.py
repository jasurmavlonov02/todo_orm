from service import login_page,register_page,logout_page


def menu():
    print("""
            Login => 1
            Register => 2
            Logout => 3
            Exit => q
          """)
    return input("your choice => ")



def run():
    while True:
        choice = menu()
        
        if choice == "1":
            username = input('Username : ')
            password = input('Password : ')
            response = login_page(username,password)
            print(response)
            
        elif choice == "2":
            pass
            
        elif choice == "3":
            response = logout_page()
            print(response)
        
        elif choice == "q":
            break
            
        else:
            print("Invalid choice..")
            
            
