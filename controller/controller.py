from models.users import BaseUser

def create_user():
    # Inputs

    # Validation and Creation
    new_user = BaseUser.create(...)

    # Return Created User
    return new_user