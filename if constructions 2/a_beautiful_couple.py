a, b = int(input("Введите 2 числа для сравнения: ")), int(input())
count = 0

if a % 7 == 0:
	count += 1
	if b % 3 == 0:
		count += 1
		print(count)
	else:
		print(count)
else:
	print(count)