class BaseUser:
    # Class Attributes
    id_counter = 1
    users = []

    def __init__(self, f_name, l_name, pw):
        self.__id = self.get_new_id()
        self.first_name = f_name
        self.last_name = l_name
        self.password = pw
        # self.id

    # Getter
    @property
    def id(self):
        return self.__id

    """
     This setter works, but an ID attribute must not have a setter.
     @id.setter
     def id(self, value):
         self.__id = value
    """

    @classmethod
    def get_new_id(cls):
        cls.id_counter += 1
        return cls.id_counter - 1

    # TODO: Move to Auth
    @classmethod
    def has_logged_user(cls):
        return bool(cls.logged_user)

    @classmethod
    def create(cls, f_name, l_name, pw):
        # 1. Validations
        if not f_name.strip():
            print("First Name cannot be empty.")

        if not l_name.strip():
            print("Last Name cannot be empty.")

        if not pw.strip():
            print("Password cannot be empty.")

        # 2. Instance Creation
        new_user = cls(f_name, l_name, pw)

        # 3. Users Collection Append
        cls.users.append(new_user)
        return new_user

    def __repr__(self):
        return f"{self.last_name}, {self.first_name}"

class Staff(BaseUser):
    def __init__(self, f_name, l_name, pw, salary):
        super().__init__(f_name, l_name, pw)
        self.salary = 0

    @classmethod
    def create(cls, f_name, l_name, pw):
        return super().create(f_name, l_name, pw)
