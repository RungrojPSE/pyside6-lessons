# Fixing f2py Compilation for Python 3.10

## Problem
- Python 3.13 compilation works → creates `fortran_lstsq.cp313-win_amd64.pyd`
- Python 3.10 compilation fails → need `fortran_lstsq.cp310-win_amd64.pyd`
- `.pyd` files are Python version-specific and cannot be shared between versions

## Solution Steps

### Step 1: Check if Python 3.10 has numpy
```powershell
D:\desktop_data\Pyside6\Qt\.conda\python.exe -c "import numpy; print(numpy.__version__)"
```

### Step 2: Install/Upgrade numpy in Python 3.10 (if needed)
```powershell
D:\desktop_data\Pyside6\Qt\.conda\python.exe -m pip install --upgrade numpy
```

### Step 3: Check for C compiler
f2py needs a C compiler. Check if you have one:
```powershell
where gcc
where gfortran
```

### Step 4: Install MinGW-w64 (if needed)
If you don't have gcc/gfortran, you need to install them. Since you're using UCRT64:
```bash
# In UCRT64 Shell
pacman -S mingw-w64-ucrt-x86_64-gcc
pacman -S mingw-w64-ucrt-x86_64-gcc-fortran
```

### Step 5: Ensure PATH includes compiler
Make sure your PATH includes the UCRT64 bin directory:
```powershell
$env:PATH += ";C:\msys64\ucrt64\bin"
```

### Step 6: Try compilation with Python 3.10
```powershell
D:\desktop_data\Pyside6\Qt\.conda\python.exe -m numpy.f2py -c lstsq_module.f90 -m fortran_lstsq -llapack -lblas
```

### Step 7: Verify the module was created
```powershell
ls fortran_lstsq*.pyd
```

You should see: `fortran_lstsq.cp310-win_amd64.pyd`

## Alternative: Use Python 3.13 for Everything

If fixing Python 3.10 is too complex, you could:
1. Install PySide6 in your Python 3.13 environment
2. Use Python 3.13 for the entire project

```powershell
python -m pip install PySide6 pyqtgraph
python main.py
```

## Quick Test Script

Run this to diagnose the Python 3.10 environment:
```powershell
D:\desktop_data\Pyside6\Qt\.conda\python.exe -c "import sys; print('Python:', sys.version); import numpy; print('NumPy:', numpy.__version__); from numpy import f2py; print('f2py: OK')"
```
