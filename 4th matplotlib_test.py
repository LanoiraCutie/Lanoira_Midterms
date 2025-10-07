import matplotlib.pyplot as plt
import numpy as np

# Create figure and axis
fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(projection='polar'))

# Generate angles
theta = np.linspace(0, 2*np.pi, 1000)

# Create flower petals using rose curve equation
# r = a * cos(k * theta) where k determines number of petals
k = 5  # Number of petals
a = 2  # Size of petals
r = a * np.abs(np.cos(k * theta))

# Plot the flower
ax.plot(theta, r, 'magenta', linewidth=2)
ax.fill(theta, r, 'pink', alpha=0.7)

# Add flower center
center_theta = np.linspace(0, 2*np.pi, 100)
center_r = np.ones_like(center_theta) * 0.3
ax.plot(center_theta, center_r, 'yellow', linewidth=4)
ax.fill(center_theta, center_r, 'gold')

# Customize the plot
ax.set_ylim(0, 2.5)
ax.set_title('flower yarn', fontsize=16, pad=20)
ax.grid(True, alpha=0.3)
ax.set_rticks([])  # Remove radial tick labels
ax.set_thetagrids([])  # Remove angular tick labels

# Show the plot
plt.tight_layout()
plt.show()
