student = [
    ("Praise", 15),
    ("Bukky", 16),
    ("Peterpaul", 19),
    ("Victor", 18),
    ("Bola", 14),
    ("Balikis", 20)
]

student_info = {
    "Praise": {"age": 13, "grade": "8"},
    "Bukky": {"age": 16, "grade": "8"},
    "Peterpaul": {"age": 16, "grade": "9"},
    "Victor": {"age": 15, "grade": "7"},
    "Bola": {"age": 14, "grade": "6"},
    "Balikis": {"age": 17, "grade": "9"},
}

for name, score in student :
    print(f"{name} - {score}")

for name, score in student:
    if name in student_info:
        student_info[name]['score'] = score

student_details = input("Enter the student's name to view their details: ")
# check if student name is in the dictionary
if student_details in student_info and score is not None:
    details = student_info[student_details]
    print(f"{student_details} - Score: {score} - Age: {details['age']} - Grade: {details['grade']}")


average_score = sum(score for key, score in student) / len(student)
highest_score = max(score for key, score in student)
lowest_score = min(score for key, score in student)
print(f"Average: {average_score}")
print(f"Highest Score: {highest_score}")
print(f"Lowest Score: {lowest_score}")
