from models.users import BaseUser, Staff



ian = BaseUser("Ian", "Sube", "Password123!")

pam = Staff("Pam", "Gutierrez", "Ngeks...", "1000000")

print(ian)
print(pam)









# Model
# class Auth:
#     logged_user = None
#     pass


# Init
# ian = User("Ian", "Sube", "Password123!")
# marod = User("Ethan", "Picachu", "pass")
# pam = User("Pam", "", "")

# View
# def show_menu():
#     print("Showing menu")

# def show_login_menu():
#     print("Showing Login")

# def create_user():
#     f_name = input("What's your First name? ")
#     l_name = input("What's your Last name? ")
#     pw = input("What's your Password? ")
        
#     User.create()


# running = True

# while running:
    # if User.has_logged_user():
    #     show_menu()
    # else:
    #     show_login_menu()

    # break