#!/bin/bash
# Compile and run the Java Study Planner

echo "Compiling StudyPlannerApp.java..."
javac StudyPlannerApp.java

if [ $? -ne 0 ]; then
    echo "Compilation failed. Make sure Java is installed."
    exit 1
fi

echo "Compilation successful!"
echo "Running Study Planner..."
java StudyPlannerApp
