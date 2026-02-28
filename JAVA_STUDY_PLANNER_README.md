# Java Study Planner - Console Application

A standalone console-based study planner application written in Java for managing daily study tasks and tracking progress.

## Features

- **View Study Plan**: Display all your daily study tasks
- **Add Tasks**: Create new study tasks with day numbers and titles
- **Update Status**: Mark tasks as "Not started", "In progress", or "Done"
- **Interactive Menu**: Easy-to-use command-line interface

## Requirements

- Java Development Kit (JDK) 8.0 or higher
- Terminal/Command Prompt

## How to Run

### Windows
Double-click `run_study_planner.bat` or open Command Prompt and run:
```bash
javac StudyPlannerApp.java
java StudyPlannerApp
```

### macOS / Linux
Open Terminal and run:
```bash
./run_study_planner.sh
```

Or manually:
```bash
javac StudyPlannerApp.java
java StudyPlannerApp
```

## Usage Example

```
--- Study Planner ---
1. View plan
2. Add task
3. Update status
4. Exit
Choose: 1

1. Day 1 | Setup + Hello World | Not started
2. Day 2 | Variables + Data Types | Not started
3. Day 3 | if/else + switch | Not started
```

### Menu Options

**1. View Plan**
- Shows all tasks with their day, title, and current status

**2. Add Task**
- Enter day number and task title
- New tasks are added to the planner

**3. Update Status**
- Select a task from the list
- Choose new status: Not started (1), In progress (2), or Done (3)

**4. Exit**
- Close the application

## Default Study Topics

The app comes with sample Java topics:
- Day 1: Setup + Hello World
- Day 2: Variables + Data Types
- Day 3: if/else + switch

You can add more topics by using the "Add task" option (menu choice 2).

## Customization

To change the default topics, edit `StudyPlannerApp.java` and modify the initialization section:

```java
tasks.add(new StudyTask(1, "Your Topic Here"));
tasks.add(new StudyTask(2, "Another Topic"));
```

Then recompile and run the application.

## Integration with Web App

This Java application runs independently as a console app. To integrate it with your Flask web application, see the integration guide in the parent project documentation.
