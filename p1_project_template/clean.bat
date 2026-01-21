@echo off
echo --- PyInstaller Cleanup Script ---

REM Remove the 'build' directory
if exist build (
    echo Deleting 'build' directory...
    rd /s /q build
) else (
    echo 'build' directory not found.
)

REM Remove the 'dist' directory
if exist dist (
    echo Deleting 'dist' directory...
    rd /s /q dist
) else (
    echo 'dist' directory not found.
)