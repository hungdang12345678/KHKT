gen = (x for x in range(16) if x % 3 == 0)

first = next(gen)   # giá trị đầu
second = next(gen)   # giá trị thứ 2

print(first, second)