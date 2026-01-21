import sys
import os

# Add MSYS2 UCRT64 bin to PATH for LAPACK/BLAS DLLs
msys_paths = [
    r"C:\msys64\ucrt64\bin",
    r"C:\msys64\mingw64\bin",
]

for path in msys_paths:
    if os.path.exists(path):
        os.environ['PATH'] = path + os.pathsep + os.environ.get('PATH', '')
        if hasattr(os, 'add_dll_directory'):
            os.add_dll_directory(path)
        break

import numpy as np

print("Step 1: Importing fortran_lstsq module...")
try:
    import fortran_lstsq
    print("SUCCESS: Module imported!")
except Exception as e:
    print(f"FAILED: {e}")
    sys.exit(1)

print("\nStep 2: Checking module contents...")
print("Available:", [x for x in dir(fortran_lstsq) if not x.startswith('_')])

print("\nStep 3: Testing solve_lstsq function...")
# Create simple test data: y = 2*x + 3
x = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
y = 2.0 * x + 3.0

# Create design matrix [x, ones]
A = np.column_stack([x, np.ones(len(x))])

print(f"A shape: {A.shape}")
print(f"y shape: {y.shape}")

# Convert to Fortran order
A_f = np.asfortranarray(A, dtype=np.float64)
y_f = np.asfortranarray(y, dtype=np.float64)

print("\nStep 4: Calling Fortran function...")
try:
    result = fortran_lstsq.solve_lstsq(A_f, y_f)
    print(f"SUCCESS: Result = {result}")
    print(f"Expected: [2.0, 3.0]")
    print(f"Slope: {result[0]:.10f}")
    print(f"Intercept: {result[1]:.10f}")
    
    if abs(result[0] - 2.0) < 1e-10 and abs(result[1] - 3.0) < 1e-10:
        print("\n✓ TEST PASSED!")
    else:
        print("\n⚠ Results differ from expected")
except Exception as e:
    print(f"FAILED: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
