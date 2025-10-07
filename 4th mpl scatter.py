import matplotlib.pyplot as plt
import numpy as np

# Sample data
x = np.array([1,2,3,4,5,8,1,2,4,6,12,1,5,8,3,56,2,6,1])
y = np.array([5,7,4,3,6,2,8,4,3,5,1,7,8,4,3,2,5,6,7])

plt.scatter(x, y, marker = 'x', color = 'r')
plt.title("This is a title")
plt.xlabel("X axis")
plt.ylabel("Y axis")
plt.grid()
plt.show()