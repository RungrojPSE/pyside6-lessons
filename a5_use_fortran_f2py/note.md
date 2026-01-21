# NOTE

```sh {powershell}
gfortran lstsq.f90 -llapack -lblas
```

```sh {UCRT64 Shell}
# install lapack
pacman -S mingw-w64-ucrt-x86_64-lapack

# check
ls /ucrt64/lib | grep lapack
ls /ucrt64/lib | grep blas

# results
# liblapack.a
# libopenblas.a
```

```sh {powershell}
f2py -c lstsq.f90 -m lstsq

python -m f2py -c lstsq.f90 -m lstsq

python -m numpy.f2py -c lstsq_module.f90 -m fortran_lstsq -llapack -lblas

# I can found the dll files in the following path
# C:\msys64\ucrt64\bin\liblapack.dll
# C:\msys64\ucrt64\bin\libopenblas.dll

# I can run this cmd
python -m numpy.f2py -c lstsq_module.f90 -m fortran_lstsq -L/ucrt64/lib -lopenblas

```


```sh {UCRT64 Shell}
# install packages
pacman -S mingw-w64-ucrt-x86_64-lapack
pacman -S mingw-w64-ucrt-x86_64-openblas
pacman -S mingw-w64-ucrt-x86_64-python
pacman -S mingw-w64-ucrt-x86_64-python-pip
pacman -S mingw-w64-ucrt-x86_64-python-numpy
pacman -S mingw-w64-ucrt-x86_64-meson
pacman -S mingw-w64-ucrt-x86_64-ninja

pip install pyinstaller

# Use pacman for anything with compiled code for example:

pacman -S mingw-w64-ucrt-x86_64-numpy
pacman -S mingw-w64-ucrt-x86_64-scipy
pacman -S mingw-w64-ucrt-x86_64-pandas
pacman -S mingw-w64-ucrt-x86_64-pyside6
pacman -S mingw-w64-ucrt-x86_64-matplotlib



cd /d/desktop_data/Pyside6/pyside6_lessons/a5_use_fortran_f2py

python -m numpy.f2py -c lstsq_module.f90 -m fortran_lstsq -L/ucrt64/lib -lopenblas

python test_fortran.py


pyinstaller --noconsole --onefile --name LeastSquaresApp main.py

```

I have install
```
pacman -S mingw-w64-ucrt-x86_64-lapack
pacman -S mingw-w64-ucrt-x86_64-openblas
pacman -S mingw-w64-ucrt-x86_64-python
pacman -S mingw-w64-ucrt-x86_64-python-numpy
pacman -S mingw-w64-ucrt-x86_64-meson
pacman -S mingw-w64-ucrt-x86_64-ninja

Use pacman for anything with compiled code:

pacman -S mingw-w64-ucrt-x86_64-numpy
pacman -S mingw-w64-ucrt-x86_64-scipy
pacman -S mingw-w64-ucrt-x86_64-pandas
pacman -S mingw-w64-ucrt-x86_64-pyside6
pacman -S mingw-w64-ucrt-x86_64-matplotlib

```

```
groj@DESKTOP-9O12OJ9 UCRT64 /d/desktop_data/Pyside6/pyside6_lessons/a5_use_fortran_f2py
$ python
Python 3.12.11 (main, Jun  7 2025, 12:31:34)  [GCC UCRT 15.1.0 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> import numpy
>>>
```

but when I run when run
```
python -m numpy.f2py -c lstsq_module.f90 -m fortran_lstsq -L/ucrt64/lib -lopenblas
``` I get error
```

groj@DESKTOP-9O12OJ9 UCRT64 /d/desktop_data/Pyside6/pyside6_lessons/a5_use_fortran_f2py
$ python -m numpy.f2py -c lstsq_module.f90 -m fortran_lstsq -L/ucrt64/lib -lopenblas
Cannot use distutils backend with Python>=3.12, using meson backend instead.
Using meson backend
Will pass --lower to f2py
See https://numpy.org/doc/stable/f2py/buildtools/meson.html
Reading fortran codes...
        Reading file 'lstsq_module.f90' (format:free)
Post-processing...
        Block: fortran_lstsq
                        Block: solve_lstsq
In: :fortran_lstsq:lstsq_module.f90:solve_lstsq
param_eval: got "eval() arg 1 must be a string, bytes or code object" on 8
Applying post-processing hooks...
  character_backward_compatibility_hook
Post-processing (stage 2)...
Building modules...
    Building module "fortran_lstsq"...
    Generating possibly empty wrappers"
    Maybe empty "fortran_lstsq-f2pywrappers.f"
        Constructing wrapper function "solve_lstsq"...
          x = solve_lstsq(a,b,[m,n])
    Wrote C/API module "fortran_lstsq" to file "./fortran_lstsqmodule.c"
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "C:/msys64/ucrt64/lib/python3.12/site-packages/numpy/f2py/__main__.py", line 5, in <module>
    main()
  File "C:/msys64/ucrt64/lib/python3.12/site-packages/numpy/f2py/f2py2e.py", line 784, in main
    run_compile()
  File "C:/msys64/ucrt64/lib/python3.12/site-packages/numpy/f2py/f2py2e.py", line 756, in run_compile
    builder.compile()
  File "C:/msys64/ucrt64/lib/python3.12/site-packages/numpy/f2py/_backends/_meson.py", line 190, in compile
    self.run_meson(self.build_dir)
  File "C:/msys64/ucrt64/lib/python3.12/site-packages/numpy/f2py/_backends/_meson.py", line 183, in run_meson
    self._run_subprocess_command(setup_command, build_dir)
  File "C:/msys64/ucrt64/lib/python3.12/site-packages/numpy/f2py/_backends/_meson.py", line 179, in _run_subprocess_command
    subprocess.run(command, cwd=cwd, check=True)
  File "C:/msys64/ucrt64/lib/python3.12/subprocess.py", line 548, in run
    with Popen(*popenargs, **kwargs) as process:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:/msys64/ucrt64/lib/python3.12/subprocess.py", line 1026, in __init__
    self._execute_child(args, executable, preexec_fn, close_fds,
  File "C:/msys64/ucrt64/lib/python3.12/subprocess.py", line 1538, in _execute_child
    hp, ht, pid, tid = _winapi.CreateProcess(executable, args,
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [WinError 2] The system cannot find the file specified

```