a = int(input("Введите подпись агента_х: "))
count = 0

if a // 10 == 5:
    count += 1
    if a % 10 == 5:
        count += 1
elif a % 10 == 5:
    count += 1
else:
    count = count

if count == 0 or count == 2:
    print("NO")
else:
    print("YES")
