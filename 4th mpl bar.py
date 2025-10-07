import matplotlib.pyplot as plt
import numpy as np

x = np.array(["A", "B", "C", "D"])
y = np.array([3, 8, 1, 10])
plt.bar(x, y, color = 'g')
plt.title("This is a title")
plt.xlabel("X axis")
plt.ylabel("Y axis")
plt.show()