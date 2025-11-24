# Task Manager with Productivity Scoring

A Python-based command-line task management system that helps you organize your daily tasks, track work sessions with timers, manage breaks, and calculate a **productivity score** based on your performance.

## Overview

This program allows you to:
- Create a daily task list (up to 51 tasks)
- Set customizable timers for each task
- Schedule work breaks between sessions
- Track task completion status
- Calculate individual task scores based on time spent
- Generate an overall productivity score for the day

## Features

### 1. **Task Management**
- Add up to 51 tasks for your day
- View all tasks in an organized list with unique identifiers
- Tasks are stored in a dictionary for easy reference
- Exit task entry by typing `"none"`, `"no"`, or leaving the input blank

### 2. **Timer Functionality**
- Set customizable work session timers (in minutes)
- Real-time countdown display in `HH:MM:SS` format
- Automatic notifications when timer completes
- Option to take breaks between work sessions

### 3. **Break Management**
- Optional break timers after completing each task
- Customizable break duration (in minutes)
- Same countdown functionality as work timers

### 4. **Productivity Scoring System**

The program calculates scores based on time invested:

- **Task Score Formula**: `score = total_time / 30`
  - Where `total_time` is the sum of all timer durations for a single task
  - The divisor (30) standardizes the scoring metric

- **Overall Score**: Sum of all individual task scores
  - Reflects your total productivity throughout the day
  - Higher scores indicate more time invested in tasks

### 5. **Task Completion Tracking**
- Confirm task completion after each session
- Option to retry uncompleted tasks with additional sessions
- Accumulate scores across multiple attempts

## Installation

### Requirements
- Python 3.6 or higher
- No external dependencies (uses only the standard library)

### Setup
1. Download or clone the `tasks.py` file
2. Ensure Python is installed on your system
3. Navigate to the directory containing the file

## Usage

### Running the Program

```bash
python tasks.py
```

### Step-by-Step Workflow

#### 1. **Add Tasks**
```
The first task: Study Python
The next task: Complete Project Report
The next task: 
```
- Enter task names when prompted
- Press `Enter` with an empty input to finish adding tasks
- Alternatively, type `"none"` or `"no"` to stop

#### 2. **Complete Each Task**
For each task, you'll be asked:

**Question 1**: *"Want to set a timer for this task? (yes/no) or (y/n):"*
- Type `yes`, `y`, `YES`, or `Y`
- Enter the timer duration in minutes
- The countdown will display in real-time

**Question 2**: *"Want a break after a session of work? (yes/no) or (y/n):"*
- Type `yes`, `y`, `YES`, or `Y` if you need a break
- Enter break duration in minutes
- The break timer will count down

**Question 3**: *"Did you complete this task? (yes/no) or (y/n):"*
- Type `yes` or `y` to mark the task as complete and move to the next
- Type `no` or `n` to retry the same task with an additional session

#### 3. **View Results**
After completing all tasks, you'll see:
- List of all your tasks with their identifiers
- Total number of tasks
- Your overall productivity score for the day

### Example Session

```
The first task: Study Mathematics
Want to set a timer for this task? (yes/no) or (y/n): yes
Enter the time you want to set the timer for (in Minutes): 45
Timer set for 45 minutes.
00:45:00
00:44:59
...
00:00:01
00:00:00
Timer completed!

Want a break after a session of work? (yes/no) or (y/n): yes
Enter the time you want to set the break for (in Minutes): 15
Break set for 15 minutes.
00:15:00
...
00:00:00
Timer completed!

Did you complete this task? (yes/no) or (y/n): yes
Great! Moving to the next task.
You got 1.5 points for this task.

The next task: Code Review
...
```

## Key Functions

### `timer(x)`
- **Purpose**: Runs a countdown timer for `x` minutes
- **Parameters**: `x` (integer) - duration in minutes
- **Output**: Real-time HH:MM:SS display, updates every second

### `score(score_list)`
- **Purpose**: Calculates productivity score for a single task
- **Parameters**: `score_list` (list) - contains timer durations
- **Returns**: Score value (float)
- **Calculation**: Sum of list / 30

### `total_score(all_scores)`
- **Purpose**: Calculates overall daily productivity score
- **Parameters**: `all_scores` (list) - contains all individual task scores
- **Returns**: Overall score (float)
- **Calculation**: Sum of all task scores

### `response()`
- **Purpose**: Manages the interactive workflow for each task
- **Features**:
  - Prompts for timer setup
  - Handles break sessions
  - Tracks task completion
  - Recursively calls itself for incomplete tasks
  - Calculates and displays task scores

## Scoring Logic

### How Scores Are Calculated

1. **Per Task**: If you spend 45 minutes on a task: `45 / 30 = 1.5 points`
2. **With Multiple Sessions**: 
   - First session: 30 minutes → 30/30 = 1.0 points
   - Second session: 20 minutes → (30 + 20)/30 = 1.67 points
   - Total for task: 1.67 points
3. **Daily Total**: Sum of all task scores

### Interpreting Your Score
- **Higher score** = More time invested in productive work
- Use this metric to track your consistency and work commitment over time

## Example Output

```
Here are your tasks for today:
Total number of tasks for today are: 3

task_0 : Study Python
task_1 : Complete Project Report
task_2 : Code Review

All tasks for today are completed!
Your overall productivity score for today is: 4.567 points.
Done for today! See you tomorrow!
```

## Notes

- Input is **case-insensitive** (yes/no/y/n accepted in any case)
- Timer display updates in real-time using `\r` (carriage return)
- Scores are rounded to 3 decimal places for readability
- Empty input automatically triggers "end of task entry" state
- Recursive calls to `response()` allow multiple sessions per task

## License

This project is open-source and available for personal and educational use.

## Author

Created as a productivity and time-management tool for daily task tracking and performance analysis.
