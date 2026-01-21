import sys
import os

print("Python version:", sys.version)
print("Current directory:", os.getcwd())
print("Python executable:", sys.executable)
print()

# Check if the .pyd file exists
pyd_file = "fortran_lstsq.cp313-win_amd64.pyd"
if os.path.exists(pyd_file):
    print(f"✓ Found {pyd_file}")
    print(f"  Size: {os.path.getsize(pyd_file)} bytes")
else:
    print(f"✗ {pyd_file} not found")
print()

# Try to import
print("Attempting to import fortran_lstsq...")
try:
    import fortran_lstsq
    print("✓ SUCCESS: Module imported!")
    print()
    print("Available attributes:")
    for attr in dir(fortran_lstsq):
        if not attr.startswith('_'):
            print(f"  - {attr}")
    print()
    
    # Check if solve_lstsq exists
    if hasattr(fortran_lstsq, 'solve_lstsq'):
        print("✓ solve_lstsq function found")
        print(f"  Type: {type(fortran_lstsq.solve_lstsq)}")
    else:
        print("✗ solve_lstsq function NOT found")
        
except ImportError as e:
    print(f"✗ ImportError: {e}")
    print()
    print("This usually means:")
    print("  1. Missing DLL dependencies (LAPACK/BLAS)")
    print("  2. Wrong Python version (need cp313)")
    print("  3. Missing Visual C++ Redistributable")
    
except Exception as e:
    print(f"✗ Unexpected error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
