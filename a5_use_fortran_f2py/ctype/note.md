Short answer: **Yes — using `ctypes` + a `.dll` is the *correct* and *portable* way in your case.**
Long answer below, with **why**, **how**, and **what to do instead of f2py**.

---

## ✅ Key conclusion (important)

> **A `.dll` built in UCRT64 CAN be used on Windows via `ctypes`, even when a `.pyd` cannot.**

### Why this matters for you:

* `.pyd` = **Python-extension binary**
* `.dll` = **plain C ABI library**
* Python **does NOT care** how a `.dll` was built, as long as:

  * the ABI is C-compatible
  * dependencies are available

---

## 🔴 Why `.pyd` fails but `.dll` works

### `.pyd` problems in UCRT64

A `.pyd`:

* Is tightly coupled to:

  * Python version (3.12)
  * Python build (UCRT vs MSVC)
  * NumPy build
* Must match **exact CPython ABI**
* MSYS2 → Windows mismatch = ❌

This is why:

```
fortran_lstsq.cp312-mingw_x86_64_ucrt_gnu.pyd
```

works **only** inside MSYS2 Python.

---

### `.dll` advantages

A `.dll`:

* Uses **plain C ABI**
* Loaded dynamically at runtime
* No Python ABI dependency
* Works with:

  * CPython (official)
  * PyInstaller
  * Any Windows environment

✔ **This is how SciPy, OpenBLAS, MKL work internally**

---

## ✅ Recommended architecture (BEST PRACTICE)

```
Fortran
  ↓
ISO_C_BINDING
  ↓
C ABI (.dll)
  ↓
ctypes
  ↓
Python / PySide6 / PyInstaller
```

---

## 🧠 What you must do differently in Fortran

### ❌ BAD (f2py-style)

```fortran
subroutine solve_lstsq(A, b, x, m, n)
```

### ✅ GOOD (ctypes-style)

```fortran
subroutine solve_lstsq(A, b, x, m, n) bind(C, name="solve_lstsq")
```

Use **`ISO_C_BINDING`** types.

---

## ✅ Correct Fortran code (ctypes-safe)

```fortran
module lstsq_c
  use iso_c_binding
  implicit none

contains

subroutine solve_lstsq(A, b, x, m, n) bind(C, name="solve_lstsq")
  use iso_c_binding
  implicit none

  integer(c_int), value :: m, n
  real(c_double), intent(in)  :: A(m, n)
  real(c_double), intent(in)  :: b(m)
  real(c_double), intent(out) :: x(n)

  ! LAPACK locals
  integer(c_int) :: nrhs, lda, ldb, info, lwork
  real(c_double), allocatable :: A_work(:,:), b_work(:), work(:)

  nrhs = 1
  lda = m
  ldb = max(m, n)

  allocate(A_work(m, n))
  allocate(b_work(ldb))

  A_work = A
  b_work(1:m) = b
  if (ldb > m) b_work(m+1:ldb) = 0.0d0

  lwork = -1
  allocate(work(1))
  call dgels('N', m, n, nrhs, A_work, lda, b_work, ldb, work, lwork, info)

  lwork = int(work(1))
  deallocate(work)
  allocate(work(lwork))

  call dgels('N', m, n, nrhs, A_work, lda, b_work, ldb, work, lwork, info)

  if (info == 0) then
    x = b_work(1:n)
  else
    x = 0.0d0
  end if

  deallocate(A_work, b_work, work)

end subroutine solve_lstsq

end module lstsq_c
```

---

## 🛠️ Build the DLL (UCRT64)

```bash
gfortran -shared -O2 \
  lstsq_c.f90 \
  -o lstsq.dll \
  -lopenblas \
  -Wl,--export-all-symbols
```

Verify export:

```bash
nm -g lstsq.dll | grep solve_lstsq
```

---

## 🐍 Python side (ctypes)

```python
import ctypes
import numpy as np

lib = ctypes.CDLL("./lstsq.dll")

lib.solve_lstsq.argtypes = [
    np.ctypeslib.ndpointer(dtype=np.float64, flags="F_CONTIGUOUS"),
    np.ctypeslib.ndpointer(dtype=np.float64, flags="F_CONTIGUOUS"),
    np.ctypeslib.ndpointer(dtype=np.float64, flags="F_CONTIGUOUS"),
    ctypes.c_int,
    ctypes.c_int,
]

lib.solve_lstsq.restype = None

def solve_lstsq(A, b):
    A = np.asfortranarray(A, dtype=np.float64)
    b = np.asfortranarray(b, dtype=np.float64)
    x = np.zeros(A.shape[1], dtype=np.float64, order="F")

    lib.solve_lstsq(A, b, x, A.shape[0], A.shape[1])
    return x
```

---

## 📦 PyInstaller compatibility

✅ `.dll` works perfectly
✅ Just add:

```bash
pyinstaller --onefile main.py --add-binary "lstsq.dll;."
```

No ABI hell. No `.pyd` problems.

---

## 🔥 Final verdict

| Method               | Works outside MSYS2 | PyInstaller | Stable  |
| -------------------- | ------------------- | ----------- | ------- |
| f2py `.pyd`          | ❌                   | ❌           | ❌       |
| ctypes + `.dll`      | ✅                   | ✅           | ✅       |
| C-extension via MSVC | ✅                   | ✅           | ⚠️ Hard |

---

## 🟢 My recommendation (clear)

> **STOP using f2py on Windows**
> **Use ctypes + ISO_C_BINDING**

This is how **professional scientific apps** do it.

---

If you want next:

* I can rewrite your app to use ctypes cleanly
* Bundle OpenBLAS statically
* Reduce DLL dependencies
* Give a PyInstaller `.spec` file

Just say 👍
