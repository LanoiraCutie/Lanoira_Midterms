import matplotlib.pyplot as plt
import numpy as np

# Sample data
xpoints = np.array([0, 6, 2, 1])
ypoints = np.array([0, 250, 230, 100])

#plt.plot(xpoints, ypoints) #draw points
plt.plot(xpoints, ypoints, marker = 'o') #draw points with circle
plt.title("This is a title")
plt.xlabel("X axis")
plt.ylabel("Y axis")
plt.grid()
plt.show()
