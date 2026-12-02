# TACKL – Student Productivity & Workload Analyzer

TACKL is a console-based Python application designed to help students organize academic tasks and prioritize pending work using deadline urgency and user-assigned importance.

## Features implemented in the current prototype
- Add tasks with a title, subject, deadline, importance (1–5), and estimated hours.
- View saved tasks, including deadline, days remaining, priority score/level, and status.
- Generate a priority list for pending tasks.
- Mark tasks as Done.
- Save and load task records using a CSV file.
- Validate inputs and handle invalid menu choices, unknown IDs, and malformed CSV rows.

## How priority is calculated
The program assigns an urgency value based on the time remaining until a task's deadline.

**Priority score = (urgency × 2) + importance**

Pending tasks are ranked by descending score. If scores are equal, the task with the earlier deadline comes first.

Priority levels:
- HIGH: score ≥ 13
- MEDIUM: score 9–12
- LOW: score below 9

This is a rule-based calculation, not an AI model.

## Python concepts and standard-library modules
The project uses functions, lists of dictionaries, loops, conditional statements, input validation, date calculations, CSV file handling, exception handling, and selection sort.

Standard-library modules identified in the project report:
- `csv`
- `datetime`
- `os`

No third-party Python packages are listed in the report.

## Running the project
The Python source file is not included in this upload pack because it was not provided with the report. Once the team's actual `.py` file is added, run it using:

```bash
python your_source_file.py
```

The program creates or uses `tasks.csv` for saved task data, as described in the project report.

## Current limitations and planned improvements
The report identifies the following as planned, not currently implemented:
- Workload summaries by subject
- Pending-hours and overdue-task summaries
- Weekly overload warnings
- Edit/delete functionality
- Graphical user interface

## Team members
| Name | Enrollment number |
|---|---|
| Vanshika Arya | S26CSEU2968 |
| Manya Prakash | S26CSEU3009 |
| Aditi Nunia | S26CSEU2896 |
| Akanksha Kumari | S26CSEU3104 |

## Course details
- Bennett University
- Course: Computational Thinking and Programming
- Course code: 2026CSAE100
- Academic year: 2026–27

## Documentation
The accompanying PDF is the team's **Milestone 1: Project Proposal and Initial Prototype** report. Confirm whether a newer consolidated final report is required before using it for final evaluation.

## Acknowledgements
The project report acknowledges the Python documentation for the `csv` and `datetime` modules and notes the use of AI tools for learning and initial drafting. The team states that it reviewed, tested, and extended the code.
