import os

BLUE = "\033[34m"
RED = "\033[31m"
RESET = "\033[0m"

var_name = "STUDENT_SURNAME"
surname = os.environ.get(var_name)

if surname:
    print(f"{BLUE}Змінна {var_name} знайдена! Її значення: {surname}{RESET}")
else:
    print(f"{RED}Помилка: системну змінну {var_name} не знайдено.{RESET}")