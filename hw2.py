def calculator():
    num1 = int (input('Введите первое число: '))
    num2 = int (input('Введите второе число: '))
    clc = input('Введите знак: ')

    if clc == '+':
        print(num1 + num2)
    elif clc == '-':
        print(num1 - num2)
    elif clc == '*':
        print(num1 * num2)
    elif clc == '/':
        print(num1 / num2)
    else:
        print('Ошибка')

calculator()


def login():
    login: str = input('Введите логин: ')
    password: str = input('Введите пароль: ')

    if login == 'admin' and password == '1234':
        print('Доступ разрешен')
    else:
        print('Ошибка')

login()
    
def granding():

    grade = int(input('Введите балл: '))

    if grade >= 90:
        print('Отлично')
    elif grade >= 89:
        print('Хорошо')
    elif grade >= 69:
        print('Удовлетворительно')
    else:
        print('Не сдал')

granding()

def days():
    day = int(input('Введите день недеди: '))

    days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]

    if day < 1 or day > 7:
        print("Ошибка")
    else:
        print(days[day-1])

days()