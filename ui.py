from service import login_page,register_page,logout_page,todo_add,todo_list


def menu():
    print("""
            Login => 1
            Register => 2
            Logout => 3
            Exit => q
          """)
    return input("your choice => ")


def sub_menu():
    print("""
            Add Todo => 1
            Todo List => 2
            Get Todo => 3
            Delete Todo => 4 
            Update Todo => 5
            Exit => q
            
          """)
    return input("?:")


def run():
    while True:
        choice = menu()
        
        if choice == "1":
            username = input('Username : ')
            password = input('Password : ')
            response = login_page(username,password)
            print(response)
            while True:
                sub_choice = sub_menu()
                if sub_choice == "1":
                    title = input('Title : ')
                    user_id = int(input('User ID : '))
                    response = todo_add(title,user_id)
                    print(response)
                
                elif sub_choice == "2":
                    todo_list()
                    
                
                elif sub_choice == "3":
                    pass
                
                elif sub_choice == "4":
                    pass
                
                elif sub_choice == "5":
                    pass
                
                elif sub_choice == "q":
                    break
            
            
            
        elif choice == "2":
            username = input('Username : ')
            password = input('Password : ')
            response = register_page(username,password)
            print(response)
            
        elif choice == "3":
            response = logout_page()
            print(response)
        
        elif choice == "q":
            break
            
        else:
            print("Invalid choice..")
            
            
            
if __name__ == "__main__":
    run()
