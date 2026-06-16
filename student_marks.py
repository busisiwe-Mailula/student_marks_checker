# a program that checks student's marks and determine whether they pass/fail

# a function that asks a user to input marks for 5 subjects
def get_marks():
    marks = []
    for i in range(1, 6):
        mark = float(input(f"Enter mark for subject {i} : "))
        marks.append(mark)

    return marks

# a function that calculates the average of marks


def calculate_average(marks):
    total = 0

    for mark in marks:
        total += mark

    return total/len(marks)

# a function that checks if average is pass or fail


def check_pass_fail(average):
    if average >= 50:
        return "Pass"

    else:
        return "Fail"

# a function that displays marks


def display_results(marks, average, result):
    print("\n--- Student Results ---")

    for i, mark in enumerate(marks, 1):
        print(f"Subject {i}: {mark}")

    print(f"Average: {average:.1f}")
    print(f"Result: {result}")


if __name__ == "__main__":
    # get student marks
    marks = get_marks()

    # get student average
    average = calculate_average(marks)

    # determine whether student pass/fail
    result = check_pass_fail(average)

    # display the results to the user
    display_results(marks, average, result)
