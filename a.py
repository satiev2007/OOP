from datetime import datetime
import random, string, re

# ===== USER =====
class User:
    def __init__(self, user_id, name, surname, birthday, email=None, password=None):
        self.user_id = user_id
        self.name = name
        self.surname = surname
        self.birthday = birthday
        self.email = email
        self.password = password

    def get_details(self):
        return f"{self.user_id}: {self.name} {self.surname}, {self.email}, Age: {self.get_age()}"

    def get_age(self):
        today = datetime.today()
        age = today.year - self.birthday.year
        if (today.month, today.day) < (self.birthday.month, self.birthday.day):
            age -= 1
        return age

# ===== USER SERVICE =====
class UserService:
    users = {}

    @classmethod
    def add_user(cls, user):
        cls.users[user.user_id] = user

    @classmethod
    def find_user(cls, user_id):
        return cls.users.get(user_id)

    @classmethod
    def delete_user(cls, user_id):
        cls.users.pop(user_id, None)

    @classmethod
    def get_number(cls):
        return len(cls.users)

# ===== USER UTIL =====
class UserUtil:
    @staticmethod
    def generate_user_id():
        year = str(datetime.now().year)[-2:]
        return int(year + ''.join(random.choices(string.digits, k=7)))

    @staticmethod
    def generate_password():
        return ''.join(random.choices(string.ascii_letters + string.digits, k=8))

    @staticmethod
    def generate_email(name, surname, domain="example.com"):
        return f"{name.lower()}.{surname.lower()}@{domain}"

    @staticmethod
    def validate_email(email):
        return re.match(r"^[a-z]+\.[a-z]+@[a-z]+\.[a-z]+$", email) is not None

# ===== SAMPLE RUN =====
if __name__ == "__main__":
    uid = UserUtil.generate_user_id()
    email = UserUtil.generate_email("Атай", "Сатиев")
    password = UserUtil.generate_password()
    user = User(uid, "Атай", "Сатиев", datetime(2007, 6, 17), email, password)

    UserService.add_user(user)

    print(user.get_details())
    print("Total Users:", UserService.get_number())
