import matplotlib.pyplot as plt
import numpy as np

x = np.random.normal(170, 10, 250)
plt.hist(x, bins = 20, color = 'm', edgecolor = 'k')
plt.title("This is a title")
plt.xlabel("X axis")
plt.ylabel("Y axis")
plt.show()