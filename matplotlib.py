import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [i**2 for i in x]   # y = x^2

plt.plot(x, y, marker='o')
plt.title("Đồ thị y = x^2")
plt.xlabel("x")
plt.ylabel("y")
plt.show()