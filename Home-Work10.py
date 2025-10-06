def check_age(age):
    assert age >= 18, "Доступ заборонено"
    return "Доступ дозволено, ви можете використовувати цей сервіс"

print("!!!Система перевірки віку!!!")
print("Скільки вам років?")

try:
    age = int(input("Введіть ваш вік: "))
    
    if age < 0:
        print("Вік не може бути від'ємним!!!")
    else:
        result = check_age(age)
        print(result)
        
except ValueError:
    print("Будь ласка, введіть коректне число!!!")
except AssertionError:
    print("Доступ заборонено, вам має бути 18 років або більше")