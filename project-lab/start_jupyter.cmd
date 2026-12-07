@echo off
setlocal
set "PROJECT_DIR=%~dp0"
set "PROJECT_PYTHON=D:\micromamba\envs\panda-numpy\python.exe"
if not exist "%PROJECT_PYTHON%" (
  echo The panda-numpy Python environment was not found.
  pause
  exit /b 1
)
set "JUPYTER_CONFIG_DIR=%PROJECT_DIR%outputs\.runtime\jupyter-config"
set "JUPYTER_RUNTIME_DIR=%PROJECT_DIR%outputs\.runtime\jupyter-runtime"
set "IPYTHONDIR=%PROJECT_DIR%outputs\.runtime\ipython"
set "MPLCONFIGDIR=%PROJECT_DIR%outputs\.runtime\matplotlib"
if not exist "%JUPYTER_CONFIG_DIR%" mkdir "%JUPYTER_CONFIG_DIR%"
if not exist "%JUPYTER_RUNTIME_DIR%" mkdir "%JUPYTER_RUNTIME_DIR%"
if not exist "%IPYTHONDIR%" mkdir "%IPYTHONDIR%"
if not exist "%MPLCONFIGDIR%" mkdir "%MPLCONFIGDIR%"
"%PROJECT_PYTHON%" -m jupyterlab --notebook-dir="%PROJECT_DIR%."
if errorlevel 1 pause
endlocal
