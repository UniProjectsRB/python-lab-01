# Ввод четырёх вещественных чисел, каждое с новой строки.
a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
d = float(input("d: "))

# Скобки нужны, чтобы сначала вычислились обе суммы, а потом деление.
numerator = a + b
denominator = c + d
result = numerator / denominator

print(f"Результат: {result:.2f}")

input("\nНажмите Enter, чтобы закрыть...")
