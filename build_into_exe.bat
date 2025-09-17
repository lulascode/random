@echo off
set SCRIPT=test.py
set EXENAME=test.exe
set SPECFILE=test.spec
set PYINSTALLER="C:\Users\Lukas.Riepe\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\Scripts\pyinstaller.exe"

echo =============================
echo [1/5] Lösche alte Builds...
echo =============================

if exist build (
    rmdir /s /q build
)
if exist dist (
    rmdir /s /q dist
)
if exist %SPECFILE% (
    del %SPECFILE%
)
if exist %EXENAME% (
    del %EXENAME%
)

echo.
echo =============================
echo [2/5] Baue %SCRIPT% zu EXE...
echo =============================

%PYINSTALLER% --onefile --console --add-data "buttons;buttons" %SCRIPT%

echo.
echo =============================
echo [3/5] Aufräumen...
echo =============================

if exist build (
    rmdir /s /q build
)
if exist %SPECFILE% (
    del %SPECFILE%
)
if exist __pycache__ (
    rmdir /s /q __pycache__
)

echo.
echo =============================
echo [4/5] Ergebnis
echo =============================
if exist dist\%EXENAME% (
    echo ✅ Build erfolgreich! EXE ist unter dist\%EXENAME%
) else (
    echo ❌ Build fehlgeschlagen.
)

echo.
echo =============================
echo [5/5] Fertig.
echo =============================
pause
