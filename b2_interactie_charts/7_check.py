import numpy as np
import matplotlib.pyplot as plt

# Define the parameters as specified by the user
t_x = np.linspace(0, 2*np.pi, 1000)
t_y = np.linspace(0, 4*np.pi, 1000)

# Calculate x and y
x = np.cos(t_x)
y = np.sin(t_y)

# Create the plot
plt.figure(figsize=(6, 6))
plt.plot(x, y, color='blue')
plt.title(r'Parametric Plot: $x = \cos(t)$ and $y = \sin(2t)$')
plt.xlabel(r'$x$')
plt.ylabel(r'$y$')
plt.grid(True)
plt.gca().set_aspect('equal', adjustable='box') # Ensure the axes have the same scale
plt.savefig('parametric_plot.png')
plt.close()

print("parametric_plot.png")