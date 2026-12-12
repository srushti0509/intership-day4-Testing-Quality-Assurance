
def calculate_average(marks):
    if not marks:
        raise ValueError("Marks cannot be empty")
    if any(not isinstance(m, (int, float)) or isinstance(m, bool) for m in marks):
        raise ValueError("Marks must be numbers")
    if any(m < 0 or m > 100 for m in marks):
        raise ValueError("Marks must be between 0 and 100")
    return sum(marks) / len(marks)


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 35:
        return "D"
    else:
        return "F"


def get_result(marks):
    average = calculate_average(marks)
    grade = calculate_grade(average)
    status = "Pass" if all(m >= 35 for m in marks) else "Fail"

    return {
        "average": round(average, 2),
        "grade": grade,
        "status": status
    }


if __name__ == "__main__":
    marks = [85, 90, 78, 88, 92]
    result = get_result(marks)

    print("Student Result")
    print("Marks:", marks)
    print("Average:", result["average"])
    print("Grade:", result["grade"])
    print("Status:", result["status"])
