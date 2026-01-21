@echo off
echo === Python Diagnostic ===
echo.
python --version
echo.
echo === Testing import ===
python -c "import fortran_lstsq; print('SUCCESS')"
echo.
pause
