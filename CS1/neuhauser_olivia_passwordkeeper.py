'''
┌───────────────────────────────────────────────────────────────────────────┐
│                            Password Keeper                                │
├───────────────────────────────────────────────────────────────────────────┤
│ Name: Olivia Neuhauser                                                    │
| Course: CS1                                                               |
│                                                                           │
│ Description:  A collection of functions to store given or generated       |
| websites and their corresponding usernames and passwords                  |
└───────────────────────────────────────────────────────────────────────────┘
'''


import time 
import random
import csv



def add_credentials(web_list, user_list, pass_list):
    '''
    Function used to add credentials to empty lists and store to be called back by the user
    Args:
        web_list(list): list of websites
        user_list(list): list of usernames
        pass_list(list): list of passwords
    Return/Print:
        Asks user to input website, then username, then password
        Prints that credentials have been saved
    Raises:
        None
    '''
    while True: 
        website = input("Enter website name: ")
        username = input(f"Enter username for {website}: ")
        generated = input("Would you like a generated password? ").lower()
        if "y" in generated:
            try: 
                length = int(input("How many characters would you like the password to be? "))
                web_list.append(website)
                user_list.append(username)
                pass_list.append(generate(length))
                print(f"Credentials for {website} saved.")
                break
            except ValueError:
                print("Invalid input! Please enter a valid whole number (1,2,3...) for the length.")
        else: 
            password = input(f"Enter password for {website}: ")

            if len(password) < 8: 
                print("Please make your password at least 8 characters.")
                continue
            else: 
                web_list.append(website)
                user_list.append(username)
                pass_list.append(password) 
                print(f"Credentials for {website} saved.")

def print_all(web_list, user_list, pass_list):
    '''
    Function that prints all stored values for websites and corresponding usernames/passwords
    Args:
        web_list(list): list of websites
        user_list(list): list of usernames
        pass_list(list): list of passwords
    Print/Return:
        Prints parallel combinations of websites, usernames, and passwords for however many entries there have been
    Raises:
        If web_list is empty, tells user that there is no data available to display
    '''
    if not web_list: 
        print("No data is available to display. ")
    else: 
        for i in range(len(web_list)):
            print(f"Website: {web_list[i]} | Username: {user_list[i]} | Password: {pass_list[i]}")

def find_website(web_list, user_list, pass_list): 
    '''
    Function to find the credentials for a specific given website
    Args:
        web_list(list): list of websites
        user_list(list): list of usernames
        pass_list(list): list of passwords
    Print/Return:
        Prints app searched for and matching username/password for confirmation
    Raises:
        Tells user if credentials have not been found
    '''
    search = input("Enter website name to find: ")

    if search in web_list:
        index = web_list.index(search)
        print(f"App: {web_list[index]}")
        print(f"Username: {user_list[index]}")
        print(f"Password: {pass_list[index]}")
    else:
        print(f"{search} credentials not found. ")

def change_creds(web_list, user_list, pass_list):
    '''
    Function to reenter and replace passwords/credentials for websites which already have information
    Args:
        web_list(list): List of websites
        user_list(list): List of usernames
        pass_list(list): List of passwords
    Print/Return: 
        newuser(str): Prompts user to enter new username
        newpass(str): Prompt user to enter new password
        Tells user if credentials have been successfully changed
    Raises:
        Checks for credentials and tells user if not found
    '''
    search = input("Enter website name to change credentials for: ")

    if search in web_list:
        index = web_list.index(search)
        web_list.pop(index)
        user_list.pop(index)
        pass_list.pop(index)

        newuser = input(f"Enter a new username for {search}: ")
        newpass = input(f"Enter a new password for {search}: ")

        web_list.append(search)
        user_list.append(newuser)
        pass_list.append(newpass)
        print(f"Credentials for {search} replaced successfully!")
    else:
        print(f"{search} credentials not found.")

def generate(length):
    '''
    Function to generate password of random characters from a list of capital letters, lowercase letters, numbers, and special characters.
    Args:
        length(int): Desired length of password provided by user
    Print/Return:
        pwd(str): After shuffling and joining a list of random characters of a certain length, returns the generated password
    Raises:
        None
    '''
    capitals = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    lowers = list("abcdefghijklmnopqrstuvwxyz")
    numbers = list("1234567890")
    special = list("!@#$%^&*()_-+={[]}|:;<,>.?/")

    pwd = [] 

    if length % 4 == 0: 
        num_uc = length // 4
        num_lc = length // 4
        num_n = length // 4
        num_s = length // 4

    elif length % 4 == 1:
        num_uc = length // 4 + 1
        num_lc = length // 4
        num_n = length // 4
        num_s = length // 4

    elif length % 4 == 2:
        num_uc = length // 4 + 1
        num_lc = length // 4 + 1
        num_n = length // 4
        num_s = length // 4

    elif length % 4 == 3: 
        num_uc = length // 4 + 1
        num_lc = length // 4 + 1
        num_n = length // 4 + 1
        num_s = length // 4

    for i in range(num_uc):
        pwd.append(random.choice(capitals))

    for i in range(num_lc):
        pwd.append(random.choice(lowers))

    for i in range(num_n):
        pwd.append(random.choice(numbers))

    for i in range(num_s):
        pwd.append(random.choice(special))

    random.shuffle(pwd)
    return "".join(pwd)


def main(): 
    websites = []
    usernames = []
    passwords = []
    
    while True: 
        time.sleep(1)
        print("\n---Password Menu---")
        print("1. Add new credentials")
        print("2. Display all credentials")
        print("3. Search for website credentials")
        print("4. Replace existing credentials")
        print("5. Exit ")
        choice = input("Enter your selection (1-5): ")

        if choice == "1":
            add_credentials(websites, usernames, passwords)

        elif choice == "2":
            print_all(websites, usernames, passwords)

        elif choice == "3":
            find_website(websites, usernames, passwords)

        elif choice == "4":
            change_creds(websites, usernames, passwords)

        elif choice == "5":
            print("Exiting program. ")
            name = input("Before leaving, what would you like to name the spreadsheet where your passwords will be saved? ")
            with open(name, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['Website', 'Username', 'Password']) 
                writer.writerows(zip(websites, usernames, passwords))
            break

        else: 
            print("Invalid choice, please enter a selection 1-5.")



userpassword = input("Please create a password to access the menu: ")
try: 
    userpassword
except NameError: 
    userpassword = input("Please create a password to access the menu: ")

tries = 5
while True: 
    enter = input("\nPlease enter your password to access the menu: ")
    
    if enter == userpassword:
        print("Access granted!")
        main()
    else: 
        tries -=1
        if tries > 0:
            print(f"Incorrect password.{tries} attempts remaining.")
        else:
            print("Too many incorrect attempts. Please wait five minutes before trying again.")
            time.sleep(300)
            tries = 5
            print("You can try again now.")


