#UsernameAndPassword.py


"""This program reads in a text fle of usernames and passwords and then
uses a database to log in users."""


user_list = []
pass_list = []



with open("usernamesAndPasswords-2.txt", mode = "r") as userLogin:
    for record in userLogin:
        username, password = record.split()
        user_list += [username]
        pass_list += [password]
    

user_input = input("Username: ")

if user_input in user_list:
    username_index = user_list.index(user_input)
    
    pass_input = input("Password: ")
    
    if pass_input == pass_list[username_index]:
        print("Login successful.")
    else:
        print("Invalid password.")

else:
    print(f"{user_input} is not found.")