from uuid import uuid4
from faker import Faker  # Импортируем Faker для генерации фейковых данных

fake = Faker('ru_RU')  # Создаем экземпляр генератора
# Faker() - создает генератор с английской локализацией по умолчанию
# Можно указать локализацию: Faker('ru_RU') для русских данных

def generate_user():  # Функция генерации пользователя
    """Генерирует тестового пользователя"""  # Докстринг
    return {  # Возвращаем словарь с данными
        "email": fake.email(),  # Генерируем фейковый email
        "password": fake.password(length=12),  # Генерируем пароль длиной 12 символов
        # fake.password() - генерирует случайный пароль
        # length=12 - длина пароля
        "first_name": fake.first_name(),  # Генерируем имя
        "last_name": fake.last_name(),  # Генерируем фамилию
    }
    
def generate_user_fullname():  # Функция генерации пользователя
    """Генерирует тестового пользователя"""  # Докстринг
    return {  # Возвращаем словарь с данными
        "email": fake.email(),  # Генерируем фейковый email
        "password": fake.password(length=12),  # Генерируем пароль длиной 12 символов
        # fake.password() - генерирует случайный пароль
        # length=12 - длина пароля
        "fullname": fake.name()
    }
    
def generate_register_user():
    """Валидные данные для регистрации"""
    return {
        "email": f"qa-{uuid4().hex}@example.com",
        "password": f"Qa{uuid4().hex}!",
        "full_name": fake.name(),
    }
    
def generate_user_with_invalid_email():
    """Негативная фабрика: невалидный email"""
    data = generate_register_user()
    data["email"] = "invalid-email-without-at.com"
    return data

def generate_user_with_short_password():
    """Негативная фабрика: короткий пароль"""
    data = generate_register_user()
    data["password"] = "Qa123!"
    return data

def generate_user_with_empty_full_name():
    """Негативная фабрика: пустое поле full_name"""
    data = generate_register_user()
    data["full_name"] = ""
    return data