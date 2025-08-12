a, b = int(input("Введите 2 числа для сравнения: ")), int(input())

if a < b:
	print(a, "is less than", b)
elif a > b:
	print(a, "is greater than", b)
else:
	print(a, "is equal to", b)