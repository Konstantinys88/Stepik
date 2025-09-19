# Напишите проект "Калькулятор".
# Инструкции к заданию:
# Напишите скрипт "калькулятор", который будет принимать от пользователя на вход:
# 1-е число
# арифметический знак, один из: +, -, *, /
# 2-е число
# производить сложение, вычитание, умножение или деление, в зависимости от введенного знака
# А так же предусмотрите проверку на то, что на ноль делить нельзя. И другие виды некорректно введенных данных.

def calculator():
    num_1 = input('Введите: 1-е число: ')
    arithmetic = input('Введит арифметический знак, один из: +, -, *, /, %: ')
    num_2 = input('Введите: 2-е число: ')

    res = 0

    "Проверка на то что значения преобразуются в числовой тип данных"
    try:
        number_1 = float(num_1.strip())
        number_2 = float(num_2.strip())
        arithmetic_sign = arithmetic.strip()
    except:
        print('Ошибка: ведите числовые значения.')     

    try:
        if arithmetic_sign != "+" and arithmetic_sign != "-" and arithmetic_sign != "*" and arithmetic_sign != "/" and arithmetic_sign != "%":
            return("Введены не корректные данные")
        elif arithmetic_sign == "+":
            res = number_1 + number_2
            return(f"Сумма чисел равна: {res}")
        elif arithmetic_sign == "-":
            res = number_1 - number_2    
            return(f"Вычитание чисел равно: {res}")
        elif arithmetic_sign == "*":
            res = number_1 * number_2    
            return(f"Умножение чисел равно: {res}")
        elif arithmetic_sign == "/":
            if number_2 == 0:
                return("На 0 делить нельзя")
            else:    
                res = number_1 / number_2   
                return(f"Разность чисел равно: {res}")    
        elif arithmetic_sign == "%":
            res = number_1 % number_2   
            return(f"Остаток от деления равен: {res}") 
    except:
        return("Error")

print(calculator())