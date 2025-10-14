@echo off
REM Population Synthesis Example Runner
REM This script runs the population synthesis example

echo ================================================================
echo    Population Synthesis for Traffic Forecasting
echo ================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python 3.8 or higher from:
    echo https://www.python.org/downloads/
    echo.
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo Python found!
echo.

REM Check if dependencies are installed
echo Checking dependencies...
python -c "import pandas" >nul 2>&1
if errorlevel 1 (
    echo.
    echo Installing required dependencies...
    echo This may take a few minutes...
    echo.
    pip install -r requirements.txt
    if errorlevel 1 (
        echo.
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
) else (
    echo Dependencies OK
)

echo.
echo ================================================================
echo    Running Population Synthesis
echo ================================================================
echo.

REM Run the main script
python main.py

if errorlevel 1 (
    echo.
    echo ERROR: Population synthesis failed
    pause
    exit /b 1
)

echo.
echo ================================================================
echo    Success! Generating Visualizations...
echo ================================================================
echo.

REM Run visualization
python scripts\visualization.py

echo.
echo ================================================================
echo    COMPLETE!
echo ================================================================
echo.
echo Output files created in: outputs\
echo.
echo Files created:
echo   - synthetic_households.csv
echo   - synthetic_persons.csv
echo   - synthetic_trips.csv
echo   - sumo_trips.xml
echo   - matsim_plans.xml
echo   - summary_report.txt
echo   - figures\ (visualizations)
echo.
echo To view the summary report:
echo   type outputs\summary_report.txt
echo.
echo To view visualizations:
echo   Open the files in outputs\figures\
echo.

pause

