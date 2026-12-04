# Простой скрипт для проверки работы Git
def greet(name):
    return f"Привет, {name}! Репозиторий работает отлично."

if __name__ == "__main__":
    user_name = input("Введите ваше имя: ")
    print(greet(user_name))