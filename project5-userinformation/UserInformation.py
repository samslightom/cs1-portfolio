#UserInformation.py


"""This program creates a class for the user that prompts for all of their
information, in which the program formats this information neatly."""


class UserInformation:
    """Information class will be used to store user's first name, last name
    street address, town, state, and email."""
    
    def __init__(self, first_name, last_name, street, town, state, email):
        
        
        self.UserFirstName = first_name
        self.UserLastName = last_name
        self.UserStreetAddress = street
        self.UserTown = town
        self.UserState = state
        self.UserEmail = email
        
    def display_name(self):
        print(f"{self.UserLastName.upper()}, {self.UserFirstName.upper()}")
        
    def display_address(self):
        print(self.UserStreetAddress.upper())
        print(f"{self.UserTown.upper()}, {self.UserState.upper()}")
        
def main():
        user_count = 0
        print("Enter STOP to end. Press any key + ENTER to continue.")
        
        first_name = input("Enter your first name: ")
        
        while first_name.lower() != "stop":
            last_name = input("Enter your last name: ")
            street = input("Enter your street address: ")
            town = input("Enter your town: ")
            state = input("Enter your state: ")
            email = input("Enter your email address: ")
            
            user = UserInformation(first_name, last_name, street, town, state, email)
            
            
            print()
            user_count += 1
            print(f"User {user_count}:")
            user.display_name()
            user.display_address()
            print(user.UserEmail)
            
            
            first_name = input("Enter your first name: ")
            
if __name__ == "__main__":
    main()