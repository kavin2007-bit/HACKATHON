@echo off
REM Compile and run the Java Study Planner

echo Compiling StudyPlannerApp.java...
javac StudyPlannerApp.java

if %errorlevel% neq 0 (
    echo Compilation failed. Make sure Java is installed.
    pause
    exit /b 1
)

echo Compilation successful!
echo Running Study Planner...
java StudyPlannerApp

pause
