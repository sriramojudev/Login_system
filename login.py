print("=======================================\n Welcome to the password authenticator\n=======================================")
acc_exist = False
log_lock = False
is_exit = True
while is_exit:
    if acc_exist == False:
        print("\n1. Create Account\n2. Log In\n3. Exit Program")
    else:
        print("\n2. Log In\n3. Exit Program")
    choice = input("Enter your selection: ")

    if acc_exist == True:
        if choice == "1":
            print("Account is already created so pls choose one of the following options: ")
            continue

    if choice == "1":
        print("\n--------Create an Accout--------")
        while True:
            c_name = input("Create Username: ")
            if len(c_name) < 5:
                print("The Username must be at least 5 characters")
            elif " " in c_name:
                print("Username cannot contain any spaces")
            else:
                break

        while True:
            c_word = input("Create Your Password: ")
            if len(c_word) < 8:
                print("Password must be at leat 8 characters.")

            if c_name == c_word:
                print("The Username and Password cannot match")

            if " " in c_word:
                print("The Password cannot contain any spaces")

            if len(c_word) >= 8 and c_word != c_name and " " not in c_word:
                break

        while True:
            cc_word = input("Confirm Your Password: ")
            if cc_word != c_word:
                print("Passwords Do Not match. Please try again.")
            else:
                print("\nAccount succesfully created\nReturning to the main menu\n\n")
                acc_exist = True
                break

    elif choice == "2":
        if acc_exist == False:
            print("First create an account in order to Log In")
            continue
        if log_lock == True:
            print("Your account is locked. Pls exit the program!")
            continue
        tries = 3

        while tries > 0:
            l_name = input("Username: ")
            l_word = input("Password: ")

            if l_name != c_name or l_word != c_word:
                print("incorrect credentials. Please try again!")
                tries -= 1
            else:
                print("Access granted\nWelcome", l_name, "Returning to the main menu." )
                break

        if tries == 0:
            print("Too many incorrect attempts. Login is locked.")
            log_lock = True

    elif choice == "3":
        while True:
            leave = input("Are you sure you want exit the program (Y/y) (N/n): ")
            if leave == "Y" or leave == "y":
                print("Ok Thanks for using the Secure Login authenticator\n\nGoodbye :)")
                is_exit = False
                break
            if leave == "n" or leave == "N":
                print("Returning to the main menu")  
                break          
            else:
                print("Choose eith1er 'Y/y' or 'N/n'")

    else:
        print("Invalid input choose on of the following 1,2 or 3")
    continue



        