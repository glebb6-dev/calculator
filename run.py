from calculator import Calculator

def main():
    calc = Calculator()
    print("=== Консольный калькулятор ===")
    print("Доступные операции: +  -  *  /")
    while True:
        expr = input("Введите выражение (или 'exit' для выхода): ")
        if expr.lower() == 'exit':
            print("Выход...")
            break
        try:
            a, op, b = expr.split()
            a, b = float(a), float(b)
            result = calc.calculate(a, b, op)
            print("Результат:", result)
        except Exception as e:
            print("Ошибка:", e)

if __name__ == "__main__":
    main()
