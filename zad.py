class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def work(self):
        return f"{self.name} работает"

    def get_info(self):
        return f"Имя: {self.name}, Зарплата: {self.salary}"


class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def work(self):
        return f"{self.name} пишет код на {self.programming_language}"

    def write_code(self):
        return f"{self.name} кодит"

    def get_info(self):
        return super().get_info() + f", Язык: {self.programming_language}"


class Designer(Employee):
    def __init__(self, name, salary, software):
        super().__init__(name, salary)
        self.software = software

    def work(self):
        return f"{self.name} создает дизайн в {self.software}"

    def design(self):
        return f"{self.name} делает дизайн"

    def get_info(self):
        return super().get_info() + f", Софт: {self.software}"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def work(self):
        return f"{self.name} управляет командой из {self.team_size} человек"

    def manage(self):
        return f"{self.name} руководит"

    def get_info(self):
        return super().get_info() + f", Команда: {self.team_size}"


# Проверка (полиморфизм)
employees = [
    Developer("Алекс", 3000, "Python"),
    Designer("Мария", 2500, "Figma"),
    Manager("Иван", 4000, 5)
]

for emp in employees:
    print(emp.work())

class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def make_sound(self):
        return "Какой-то звук"

    def move(self):
        return "Двигается"


class Mammal(Animal):
    def __init__(self, name, age, hair_color):
        super().__init__(name, age)
        self.hair_color = hair_color

    def make_sound(self):
        return f"{self.name} издает звук млекопитающего"

    def move(self):
        return f"{self.name} ходит"

    def feed_milk(self):
        return "Кормит молоком"


class Bird(Animal):
    def __init__(self, name, age, wing_span):
        super().__init__(name, age)
        self.wing_span = wing_span

    def make_sound(self):
        return f"{self.name} чирикает"

    def move(self):
        return f"{self.name} летает"

    def fly(self):
        return "Летит"


class Fish(Animal):
    def __init__(self, name, age, water_type):
        super().__init__(name, age)
        self.water_type = water_type

    def make_sound(self):
        return f"{self.name} молчит (рыба)"

    def move(self):
        return f"{self.name} плавает"

    def swim(self):
        return "Плывет"


# Полиморфизм
animals = [
    Mammal("Собака", 5, "черный"),
    Bird("Попугай", 2, 0.5),
    Fish("Карась", 1, "пресная")
]

for animal in animals:
    print(animal.make_sound())
    print(animal.move())

class Notifier:
    def send(self, message):
        print("Отправка сообщения:", message)


class EmailNotifier(Notifier):
    def __init__(self, email_address):
        self.email_address = email_address

    def send(self, message):
        print(f"Email на {self.email_address}: {message}")


class SMSNotifier(Notifier):
    def __init__(self, phone_number):
        self.phone_number = phone_number

    def send(self, message):
        print(f"SMS на {self.phone_number}: {message}")


class PushNotifier(Notifier):
    def __init__(self, device_token):
        self.device_token = device_token

    def send(self, message):
        print(f"Push ({self.device_token}): {message}")


def notify_all(notifiers, message):
    for notifier in notifiers:
        notifier.send(message)


# Проверка
notifiers = [
    EmailNotifier("test@mail.com"),
    SMSNotifier("+123456789"),
    PushNotifier("device123")
]

notify_all(notifiers, "Привет!")