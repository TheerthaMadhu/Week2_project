# ---------------------------------------------
# Student Grade Calculator
# Author: Your Name
# ---------------------------------------------

def calculate_grade(marks):
    """
    Returns grade and encouraging message
    based on the student's marks.
    """

    if marks >= 90:
        return "A", "Excellent! Outstanding Performance! 🌟"

    elif marks >= 80:
        return "B", "Very Good! Keep it up! 👍"

    elif marks >= 70:
        return "C", "Good Job! Keep practicing! 😊"

    elif marks >= 60:
        return "D", "You passed! Work a little harder! 💪"

    else:
        return "F", "Don't give up! Practice makes perfect! ❤️"


def get_valid_marks():
    """
    Keeps asking until valid marks are entered.
    """

    while True:
        try:
            marks = float(input("Enter marks (0-100): "))

            if 0 <= marks <= 100:
                return marks

            else:
                print("❌ Marks must be between 0 and 100.")

        except ValueError:
            print("❌ Please enter numbers only.")


def main():

    print("=" * 40)
    print("     STUDENT GRADE CALCULATOR")
    print("=" * 40)

    student_name = input("Enter student name: ").title()

    marks = get_valid_marks()

    grade, message = calculate_grade(marks)

    print("\n" + "=" * 40)
    print(f"RESULT FOR {student_name.upper()}")
    print("=" * 40)

    print(f"Marks : {marks}/100")
    print(f"Grade : {grade}")
    print(f"Message: {message}")

    print("=" * 40)


if __name__ == "__main__":
    main()