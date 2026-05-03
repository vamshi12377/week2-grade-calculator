# ============================================================
# Student Grade Calculator
# Week 2 Project - Control Flow & Data Structures
# Author: [Your Name]
# Date: [Date]
# Description: A comprehensive grade calculator that processes
#              multiple students' marks, calculates grades with
#              personalized comments, and provides class statistics.
# ============================================================

import os
import datetime


# ── GRADE LOGIC ─────────────────────────────────────────────

def calculate_grade(average):
    """Calculate letter grade and comment based on average marks."""
    if average >= 90:
        return 'A', 'Excellent! Keep up the great work!'
    elif average >= 80:
        return 'B', "Very Good! You're doing well."
    elif average >= 70:
        return 'C', 'Good. Room for improvement.'
    elif average >= 60:
        return 'D', 'Needs Improvement. Please study more.'
    else:
        return 'F', 'Failed. Please seek help from your teacher.'


def get_grade_color(grade):
    """Return ANSI color code for a grade (terminal color coding)."""
    colors = {
        'A': '\033[92m',   # Green
        'B': '\033[94m',   # Blue
        'C': '\033[93m',   # Yellow
        'D': '\033[95m',   # Magenta
        'F': '\033[91m',   # Red
    }
    return colors.get(grade, '\033[0m')


RESET = '\033[0m'


# ── INPUT HELPERS ────────────────────────────────────────────

def get_valid_number(prompt, min_val=0, max_val=100):
    """Prompt user until a valid number within [min_val, max_val] is entered."""
    while True:
        try:
            value = float(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(f"  ⚠  Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("  ⚠  Invalid input! Please enter a number.")


def get_valid_integer(prompt, min_val=1):
    """Prompt user until a valid integer >= min_val is entered."""
    while True:
        try:
            value = int(input(prompt))
            if value >= min_val:
                return value
            else:
                print(f"  ⚠  Please enter a number greater than or equal to {min_val}.")
        except ValueError:
            print("  ⚠  Invalid input! Please enter a whole number.")


def get_non_empty_string(prompt):
    """Prompt user until a non-empty string is entered."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  ⚠  This field cannot be empty!")


# ── DATA COLLECTION ──────────────────────────────────────────

def collect_student_data(num_students):
    """Collect names and marks for all students. Returns a list of dicts."""
    students = []

    for i in range(num_students):
        print(f"\n{'─' * 40}")
        print(f"  STUDENT {i + 1} of {num_students}")
        print(f"{'─' * 40}")

        name = get_non_empty_string("  Student name : ")

        print("  Enter marks for each subject (0 – 100):")
        math    = get_valid_number("    Math    : ")
        science = get_valid_number("    Science : ")
        english = get_valid_number("    English : ")

        average = round((math + science + english) / 3, 2)
        grade, comment = calculate_grade(average)

        students.append({
            'name':    name,
            'math':    math,
            'science': science,
            'english': english,
            'average': average,
            'grade':   grade,
            'comment': comment,
        })

        print(f"\n  ✔  Recorded — Average: {average:.1f}  |  Grade: {grade}")

    return students


# ── DISPLAY ──────────────────────────────────────────────────

def display_results(students):
    """Print a formatted results table to the terminal."""
    print("\n")
    print("=" * 78)
    print(f"{'RESULTS SUMMARY':^78}")
    print("=" * 78)
    print(f"  {'Name':<20} {'Math':>6} {'Science':>8} {'English':>8} {'Avg':>6}  {'Grade':^5}  Comment")
    print(f"  {'-'*20} {'-'*6} {'-'*8} {'-'*8} {'-'*6}  {'-'*5}  {'-'*30}")

    for s in students:
        color = get_grade_color(s['grade'])
        print(
            f"  {s['name']:<20} "
            f"{s['math']:>6.1f} "
            f"{s['science']:>8.1f} "
            f"{s['english']:>8.1f} "
            f"{s['average']:>6.1f}  "
            f"{color}{s['grade']:^5}{RESET}  "
            f"{s['comment']}"
        )

    print("=" * 78)


def display_statistics(students):
    """Print class-wide statistics."""
    averages = [s['average'] for s in students]
    class_avg = sum(averages) / len(averages)
    max_avg   = max(averages)
    min_avg   = min(averages)
    top       = students[averages.index(max_avg)]
    low       = students[averages.index(min_avg)]

    grade_counts = {}
    for s in students:
        grade_counts[s['grade']] = grade_counts.get(s['grade'], 0) + 1

    print(f"\n{'=' * 78}")
    print(f"{'CLASS STATISTICS':^78}")
    print(f"{'=' * 78}")
    print(f"  Total students  : {len(students)}")
    print(f"  Class average   : {class_avg:.1f}")
    print(f"  Highest average : {max_avg:.1f}  ({top['name']})")
    print(f"  Lowest average  : {min_avg:.1f}  ({low['name']})")
    print(f"\n  Grade distribution:")
    for grade in ['A', 'B', 'C', 'D', 'F']:
        count = grade_counts.get(grade, 0)
        bar   = '█' * count
        color = get_grade_color(grade)
        print(f"    {color}{grade}{RESET}  {bar}  {count} student{'s' if count != 1 else ''}")
    print(f"{'=' * 78}")

    return {
        'class_avg': class_avg,
        'max_avg':   max_avg,
        'min_avg':   min_avg,
        'top':       top,
        'low':       low,
    }


# ── SEARCH ───────────────────────────────────────────────────

def search_student(students):
    """Search for a student by name (case-insensitive partial match)."""
    query = input("\n  Enter student name to search: ").strip().lower()
    matches = [s for s in students if query in s['name'].lower()]

    if not matches:
        print(f"  No student found matching '{query}'.")
        return

    for s in matches:
        color = get_grade_color(s['grade'])
        print(f"\n  ┌─ {s['name']}")
        print(f"  │  Math: {s['math']:.1f}  Science: {s['science']:.1f}  English: {s['english']:.1f}")
        print(f"  │  Average : {s['average']:.1f}")
        print(f"  │  Grade   : {color}{s['grade']}{RESET}")
        print(f"  └  {s['comment']}")


# ── FILE EXPORT ──────────────────────────────────────────────

def save_results(students, stats):
    """Save results and statistics to a timestamped text file."""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename  = f"results_{timestamp}.txt"

    with open(filename, 'w') as f:
        f.write("STUDENT GRADE CALCULATOR — RESULTS\n")
        f.write(f"Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")

        f.write(f"{'Name':<20} {'Math':>6} {'Science':>8} {'English':>8} {'Avg':>6}  {'Grade':^5}\n")
        f.write(f"{'-'*20} {'-'*6} {'-'*8} {'-'*8} {'-'*6}  {'-'*5}\n")

        for s in students:
            f.write(
                f"{s['name']:<20} "
                f"{s['math']:>6.1f} "
                f"{s['science']:>8.1f} "
                f"{s['english']:>8.1f} "
                f"{s['average']:>6.1f}  "
                f"{s['grade']:^5}\n"
            )

        f.write("\n" + "=" * 60 + "\n")
        f.write("CLASS STATISTICS\n")
        f.write("=" * 60 + "\n")
        f.write(f"Total students  : {len(students)}\n")
        f.write(f"Class average   : {stats['class_avg']:.1f}\n")
        f.write(f"Highest average : {stats['max_avg']:.1f}  ({stats['top']['name']})\n")
        f.write(f"Lowest average  : {stats['min_avg']:.1f}  ({stats['low']['name']})\n")

    print(f"\n  ✔  Results saved to '{filename}'")


# ── MENU ─────────────────────────────────────────────────────

def show_menu():
    """Display the post-results menu and return the user's choice."""
    print("\n  What would you like to do next?")
    print("  [1] Search for a student")
    print("  [2] Save results to file")
    print("  [3] Exit")
    return input("  Choice: ").strip()


# ── MAIN ─────────────────────────────────────────────────────

def main():
    print("\n" + "=" * 78)
    print(f"{'STUDENT GRADE CALCULATOR':^78}")
    print(f"{'Week 2 Project — Control Flow & Data Structures':^78}")
    print("=" * 78)
    print()

    num_students = get_valid_integer("  How many students are you entering? ", min_val=1)
    students     = collect_student_data(num_students)

    display_results(students)
    stats = display_statistics(students)

    # Post-results menu loop
    while True:
        choice = show_menu()
        if choice == '1':
            search_student(students)
        elif choice == '2':
            save_results(students, stats)
        elif choice == '3':
            break
        else:
            print("  ⚠  Please enter 1, 2, or 3.")

    print("\n" + "=" * 78)
    print(f"{'Thank you for using the Grade Calculator!':^78}")
    print("=" * 78 + "\n")


if __name__ == "__main__":
    main()
