a, b, c = int(input("Введите число 1")), int(input("Введите число 2")), int(input("Введите число 3"))

if c == a + b:
	print("+")
elif c == a - b:
	print("-")
elif c == b - a:
	print("-")
else:
	print(":(")