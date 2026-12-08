import math

# Вариант 1: среднее арифметическое и среднее геометрическое модулей.
a = float(input("a: "))
b = float(input("b: "))

abs_a = abs(a)
abs_b = abs(b)

arithmetic_mean = (abs_a + abs_b) / 2
geometric_mean = math.sqrt(abs_a * abs_b)

print(f"Среднее арифметическое модулей: {arithmetic_mean:.2f}")
print(f"Среднее геометрическое модулей: {geometric_mean:.2f}")

input("\nНажмите Enter, чтобы закрыть...")
