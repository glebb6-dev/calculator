class Calculator:
    def calculate(self, a, b, operation) -> float:
        if operation == '+':
            return a + b
        elif operation== '-':
            return a - b
        elif operation == '*':
            return a * b
        elif operation == '/':
            if b == 0: #либо через except
                raise ValueError("Деление на ноль")
            return a / b
        else:
            raise ValueError("Неизвестная операция")
