#Food Ordering System

# this project survived my debugging, therefore it fears nothing

#code is written listening to Nirvana, Linkin Park, System of Down, Slipknot and a bit spice from Korn

class User:
    def __init__(self, username, first_name, last_name, password, birth_date, role="user"):
        self.username = username
        self.first_name = first_name
        self.last_name = last_name
        self.password = password
        self.birth_date = birth_date
        self.role = role
        self.history = []


class Admin(User):
    def __init__(self, username, first_name, last_name, password, birth_date):
        super().__init__(username, first_name, last_name, password, birth_date, role="admin")
        self.__balance = 0

    def add_balance(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance


class Food:
    def __init__(self, name, price):
        self.name = name
        self.price = price


users = []
foods = []
current_user = None

admin = Admin("admin", "Admin", "User", "1234", "2000-01-01")
users.append(admin)


def register():
    username = input("Username: ")

    for user in users:
        if user.username == username:
            print("This username already exists.")
            return

    first_name = input("First name: ")
    last_name = input("Last name: ")
    password = input("Password: ")
    birth_date = input("Birth date: ")
    role = input("Role (admin/user): ").lower()

    if role == "admin":
        user = Admin(username, first_name, last_name, password, birth_date)
    elif role == "user":
        user = User(username, first_name, last_name, password, birth_date)
    else:
        print("Invalid role. Registered as normal user.")
        user = User(username, first_name, last_name, password, birth_date)

    users.append(user)
    print("Registration successful.")


def login():
    global current_user

    username = input("Username: ")
    password = input("Password: ")

    for user in users:
        if user.username == username:
            if user.password == password:
                current_user = user
                print(f"Welcome, {user.first_name}!")
                return
            else:
                print("Wrong password.")
                return

    print("User not registered.")


def logout():
    global current_user
    current_user = None
    print("Logged out successfully.")


def show_foods():
    if not foods:
        print("No foods available.")
        return

    for i, food in enumerate(foods, start=1):
        print(f"{i}. {food.name} - {food.price} so'm")


def add_food():
    name = input("Food name: ")
    price = float(input("Food price: "))

    foods.append(Food(name, price))
    print("Food added successfully.")


def edit_food():
    show_foods()

    if not foods:
        return

    index = int(input("Choose food number: ")) - 1

    if 0 <= index < len(foods):
        foods[index].name = input("New food name: ")
        foods[index].price = float(input("New food price: "))
        print("Food updated successfully.")
    else:
        print("Invalid food number.")


def delete_food():
    show_foods()

    if not foods:
        return

    index = int(input("Choose food number: ")) - 1

    if 0 <= index < len(foods):
        foods.pop(index)
        print("Food deleted successfully.")
    else:
        print("Invalid food number.")


def buy_food():
    show_foods()

    if not foods:
        return

    index = int(input("Choose food number: ")) - 1

    if 0 <= index < len(foods):
        food = foods[index]
        current_user.history.append(food.name)

        commission = food.price * 0.10
        admin.add_balance(commission)

        print(f"You bought {food.name}.")
        print(f"Admin received 10%: {commission} so'm")
    else:
        print("Invalid food number.")


def show_history():
    if not current_user.history:
        print("You have not bought anything yet.")
        return

    print("Purchase history:")
    for item in current_user.history:
        print("-", item)


def admin_menu():
    while current_user is not None and current_user.role == "admin":
        print("\n--- Admin Menu ---")
        print("1. Add food")
        print("2. Edit food")
        print("3. Delete food")
        print("4. Show foods")
        print("5. Show admin balance")
        print("6. Logout")

        choice = input("Choose: ")

        if choice == "1":
            add_food()
        elif choice == "2":
            edit_food()
        elif choice == "3":
            delete_food()
        elif choice == "4":
            show_foods()
        elif choice == "5":
            print("Admin balance:", admin.get_balance())
        elif choice == "6":
            logout()
        else:
            print("Invalid choice.")


def user_menu():
    while current_user is not None and current_user.role == "user":
        print("\n--- User Menu ---")
        print("1. Show foods")
        print("2. Buy food")
        print("3. Purchase history")
        print("4. Logout")

        choice = input("Choose: ")

        if choice == "1":
            show_foods()
        elif choice == "2":
            buy_food()
        elif choice == "3":
            show_history()
        elif choice == "4":
            logout()
        else:
            print("Invalid choice.")


def main():
    while True:
        print("\n--- Main Menu ---")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            register()
        elif choice == "2":
            login()

            if current_user is not None:
                if current_user.role == "admin":
                    admin_menu()
                else:
                    user_menu()

        elif choice == "3":
            print("Program finished.")
            break
        else:
            print("Invalid choice.")


main()
