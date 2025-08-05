# Function to calculate grade based on average marks
def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"

# Function to summarize each student's performance
def summarize_students(student_list):
    summaries = []

    for student in student_list:
        total = sum(student["marks"])
        average = total / len(student["marks"])
        grade = calculate_grade(average)

        summaries.append({
            "name": student["name"],
            "marks": student["marks"],
            "total": total,
            "average": round(average, 2),
            "grade": grade
        })

    return summaries

# Function to calculate class average
def get_class_average(summaries):
    total_avg = sum(s["average"] for s in summaries)
    return round(total_avg / len(summaries), 2)

# Function to find the topper
def find_topper(summaries):
    return max(summaries, key=lambda s: s["average"])

# Main function to run the program
def main():
    print("Welcome to the Student Marks and Grades Summary Program!\n")
    num_students = int(input("Enter the number of students: "))
    student_list = []

    for i in range(num_students):
        name = input(f"\nEnter name of student {i+1}: ")
        marks = []
        for j in range(3):
            mark = float(input(f"Enter marks for Subject {j+1}: "))
            marks.append(mark)
        student_list.append({"name": name, "marks": marks})

    summaries = summarize_students(student_list)
    class_avg = get_class_average(summaries)
    topper = find_topper(summaries)

    print("\n--- Student Summary Report ---")
    print("{:<10} {:<6} {:<8} {:<6} {:<10}".format("Name", "Total", "Average", "Grade", "Marks"))
    for s in summaries:
        print("{:<10} {:<6} {:<8} {:<6} {}".format(s["name"], s["total"], s["average"], s["grade"], s["marks"]))

    print("\nClass Average:", class_avg)
    print(f"Topper: {topper['name']} with average {topper['average']} and grade {topper['grade']}")

if __name__ == "__main__":
    main()
