# Вариант 1: цифры суммы двузначного числа и цифры, без сборки чисел.
tens = int(input("Цифра десятков a2: "))
units = int(input("Цифра единиц a1: "))
digit = int(input("Цифра b: "))

units_sum = units + digit
carry = units_sum // 10            # перенос в разряд десятков (0 или 1)
result_units = units_sum % 10
result_tens = tens + carry

print(f"Цифра десятков суммы: {result_tens}")
print(f"Цифра единиц суммы: {result_units}")

input("\nНажмите Enter, чтобы закрыть...")
