n = int(input("Введіть натуральне число n (1 < n < 150): "))

count = 0

for m in range(1, n + 1):
    if n // m == n % m:
        count += 1

print(f"Кількість рівних дільників числа {n}: {count}")
