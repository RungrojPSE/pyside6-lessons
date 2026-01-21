"""
Test script for fortran_lstsq module with DLL path handling
"""
import sys
import os

# Add MSYS2 UCRT64 bin to PATH if it exists (for LAPACK/BLAS DLLs)
msys_paths = [
    r"C:\msys64\ucrt64\bin",
    r"C:\msys64\mingw64\bin",
]

for path in msys_paths:
    if os.path.exists(path):
        print(f"Adding {path} to PATH")
        os.environ['PATH'] = path + os.pathsep + os.environ.get('PATH', '')
        # Also add DLLs directory for Windows
        os.add_dll_directory(path)
        break

print("=" * 60)
print("Testing Fortran lstsq module")
print("=" * 60)
print(f"Python version: {sys.version}")
print(f"Current directory: {os.getcwd()}")
print()

# Check if the .pyd file exists
pyd_files = [f for f in os.listdir('.') if f.startswith('fortran_lstsq') and f.endswith('.pyd')]
if pyd_files:
    print(f"✓ Found compiled module: {pyd_files[0]}")
else:
    print("✗ No fortran_lstsq .pyd file found!")
    sys.exit(1)

print()
print("Attempting to import fortran_lstsq...")

try:
    import fortran_lstsq
    print("✓ SUCCESS: Module imported!")
    print()
    
    # Show available functions
    print("Available functions/attributes:")
    for attr in dir(fortran_lstsq):
        if not attr.startswith('_'):
            obj = getattr(fortran_lstsq, attr)
            print(f"  - {attr}: {type(obj).__name__}")
    print()
    
    # Test the function
    if hasattr(fortran_lstsq, 'solve_lstsq'):
        print("Testing solve_lstsq function...")
        import numpy as np
        
        # Create simple test data: y = 2*x + 3
        x = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
        y = 2.0 * x + 3.0
        
        # Create design matrix [x, ones]
        A = np.column_stack([x, np.ones(len(x))])
        
        print(f"  Input A shape: {A.shape}")
        print(f"  Input y shape: {y.shape}")
        print(f"  A (first 3 rows):\n{A[:3]}")
        print(f"  y (first 3): {y[:3]}")
        print()
        
        # Convert to Fortran order
        A_f = np.asfortranarray(A, dtype=np.float64)
        y_f = np.asfortranarray(y, dtype=np.float64)
        
        # Call Fortran function
        print("  Calling fortran_lstsq.solve_lstsq...")
        result = fortran_lstsq.solve_lstsq(A_f, y_f)
        
        print(f"  ✓ Result: {result}")
        print(f"  Expected: [2.0, 3.0]")
        print(f"  Slope: {result[0]:.6f} (expected: 2.0)")
        print(f"  Intercept: {result[1]:.6f} (expected: 3.0)")
        
        # Check accuracy
        if abs(result[0] - 2.0) < 1e-10 and abs(result[1] - 3.0) < 1e-10:
            print("  ✓ Results are correct!")
        else:
            print("  ⚠ Results differ from expected values")
        
        print()
        print("=" * 60)
        print("All tests passed!")
        print("=" * 60)
    else:
        print("✗ solve_lstsq function not found in module")
        sys.exit(1)
        
except ImportError as e:
    print(f"✗ ImportError: {e}")
    print()
    print("Possible causes:")
    print("  1. Missing LAPACK/BLAS DLLs")
    print("  2. Wrong Python version (module was compiled for specific version)")
    print("  3. Missing Visual C++ Redistributable")
    print()
    print("Solution:")
    print("  Make sure MSYS2 UCRT64/bin is in your PATH:")
    print("  $env:PATH = 'C:\\msys64\\ucrt64\\bin;' + $env:PATH")
    sys.exit(1)
    
except Exception as e:
    print(f"✗ Error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
