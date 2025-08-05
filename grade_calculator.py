"""
Grade Calculator
----------------
Calculates the average grade based on user input.
Supports manual entry of grades and provides letter grade output.
"""

def calculate_average(grades):
    if len(grades) == 0:
        return None
    return sum(grades) / len(grades)

def determine_letter_grade(avg):
    if avg >= 90:
        return 'A'
    elif avg >= 80:
        return 'B'
    elif avg >= 70:
        return 'C'
    elif avg >= 60:
        return 'D'
    else:
        return 'F'

def main():
    print("Welcome to the Grade Calculator!")
    grades = []

    while True:
        try:
            grade = input("Enter a grade (or type 'done' to finish): ").strip().lower()
            if grade == 'done':
                break
            grade = float(grade)
            if grade < 0 or grade > 100:
                print("Please enter a grade between 0 and 100.")
                continue
            grades.append(grade)
        except ValueError:
            print("Invalid input. Please enter a number or 'done'.")

    if grades:
        avg = calculate_average(grades)
        letter = determine_letter_grade(avg)
        print("\n📊 Results:")
        print(f"Grades entered: {grades}")
        print(f"Average Score: {avg:.2f}")
        print(f"Letter Grade: {letter}")
    else:
        print("No grades were entered.")

if __name__ == "__main__":
    main()
