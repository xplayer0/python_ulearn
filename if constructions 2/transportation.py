a, b = int(input()), int(input())

if a % b == 0 or a % (b-1) == 0 or a % (b+1) == 0:
	print("YES")
else:
	print("NO")