# Student Grade Calculator
### Week 2 Project — Control Flow & Data Structures

---

## Project Description

A command-line grade calculator that processes multiple students' marks across three subjects, calculates letter grades with personalised comments, displays a colour-coded results table, and provides class-wide statistics.

---

## What I Learned

| Concept | Where I used it |
|---|---|
| `if / elif / else` | `calculate_grade()` — mapping averages to letter grades |
| `while` loops | Input validation in `get_valid_number()` and `get_valid_integer()` |
| `for` loops | Iterating over students to collect data and display results |
| Lists & list comprehensions | `[s['average'] for s in students]` for statistics |
| Dictionaries | Storing each student's full record as a `dict` |
| `try / except` | Catching `ValueError` when non-numeric input is entered |
| Functions | 10 focused functions — each does one job |
| File I/O | `save_results()` writes a timestamped `.txt` export |
| f-strings | All formatted output and prompts |
| ANSI colour codes | Terminal colour-coding of grade letters |

---

## Features

- ✅ Processes any number of students (validated positive integer)
- ✅ Collects marks for **Math**, **Science**, and **English** (0–100)
- ✅ Full input validation with helpful error messages on every field
- ✅ Calculates average and determines letter grade (A / B / C / D / F)
- ✅ Personalised comment for each student's grade
- ✅ Colour-coded results table in the terminal
- ✅ Class statistics — average, highest, lowest, grade distribution bar chart
- ✅ Search functionality (case-insensitive partial name match)
- ✅ Save results to a timestamped `.txt` file
- ✅ Post-results menu for navigation

---

## Grading System

| Grade | Range | Comment |
|---|---|---|
| A | 90 – 100 | Excellent! Keep up the great work! |
| B | 80 – 89  | Very Good! You're doing well. |
| C | 70 – 79  | Good. Room for improvement. |
| D | 60 – 69  | Needs Improvement. Please study more. |
| F | 0  – 59  | Failed. Please seek help from your teacher. |

---

## How to Run

```bash
# Navigate to the project folder
cd week2-grade-calculator

# Run interactively
python grade_calculator.py

# Run with test data piped in
python grade_calculator.py < test_students.txt
```

**Requirements:** Python 3.6 or later. No external libraries needed.

---

## Project Structure

```
week2-grade-calculator/
│── grade_calculator.py   # Main program
│── test_students.txt     # Sample input (5 students, pipe into program)
│── results_sample.txt    # Example of a saved results file
│── README.md             # This file
└── .gitignore            # Excludes auto-generated results files
```

---

## Sample Output

```
==============================================================================
                         STUDENT GRADE CALCULATOR
                  Week 2 Project — Control Flow & Data Structures
==============================================================================

  How many students are you entering? 3

────────────────────────────────────────
  STUDENT 1 of 3
────────────────────────────────────────
  Student name : John Smith
  Enter marks for each subject (0 – 100):
    Math    : 85
    Science : 92
    English : 88

  ✔  Recorded — Average: 88.3  |  Grade: B

...

==============================================================================
                              RESULTS SUMMARY
==============================================================================
  Name                   Math  Science  English    Avg  Grade  Comment
  -------------------- ------ -------- -------- ------  -----  -----
  John Smith             85.0     92.0     88.0   88.3    B    Very Good! You're doing well.
  Sarah Johnson          78.0     81.0     85.0   81.3    B    Very Good! You're doing well.
  Michael Chen           95.0     97.0     93.0   95.0    A    Excellent! Keep up the great work!
==============================================================================

==============================================================================
                             CLASS STATISTICS
==============================================================================
  Total students  : 3
  Class average   : 88.2
  Highest average : 95.0  (Michael Chen)
  Lowest average  : 81.3  (Sarah Johnson)

  Grade distribution:
    A  █  1 student
    B  ██  2 students
==============================================================================
```

---

## Challenges & Solutions

**Challenge:** Preventing the program from crashing on bad input (letters entered instead of numbers).
**Solution:** Wrapped every `input()` call in a `while True` / `try-except ValueError` loop inside a reusable helper function (`get_valid_number`), keeping the main code clean.

**Challenge:** Aligning the results table neatly regardless of name length.
**Solution:** Used f-string format specifiers (`{value:<20}`, `{value:>6.1f}`) to fix column widths.

**Challenge:** Calculating statistics from a list of dictionaries.
**Solution:** Used a list comprehension to extract just the averages — `[s['average'] for s in students]` — then applied `sum()`, `max()`, `min()`, and `list.index()`.

**Challenge:** Adding colour without any external library.
**Solution:** Used ANSI escape codes (`\033[92m` for green, etc.) with a lookup dictionary keyed by grade letter.

---

## Author

**Name:** [Your Name]  
**Course:** Python Programming — Week 2  
**Date:** [Date]
