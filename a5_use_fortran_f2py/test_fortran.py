import numpy as np
import fortran_lstsq

# Simple test
print("Testing Fortran lstsq module...")

# Create test data
x = np.array([1.0, 2.0, 3.0, 4.0])
y = np.array([6.0, 5.0, 7.0, 10.0])

# Create design matrix
A = np.column_stack([x, np.ones(len(x))])

print(f"A shape: {A.shape}")
print(f"y shape: {y.shape}")
print(f"A:\n{A}")
print(f"y: {y}")

# Convert to Fortran order
A_fortran = np.asfortranarray(A)
y_fortran = np.asfortranarray(y)

print(f"\nCalling Fortran function...")
try:
    result = fortran_lstsq.solve_lstsq(A_fortran, y_fortran)
    print(f"Result: {result}")
    print(f"Coefficients: slope={result[0]:.4f}, intercept={result[1]:.4f}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
