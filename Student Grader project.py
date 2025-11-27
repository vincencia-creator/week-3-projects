print("=== Student Grader ===")

num_students= int(input("How many student?"))

for i in range(num_students):
    marks = float(input(f"\nEnter marks for student {i+1}: "))

    if marks >= 80:
        grade = "A"
    if marks >= 70:
        grade = "B" 
    if marks >= 60:
        grade = "C"
    if marks >= 50:
        grade = "D"
    else:
        grade = "F"  

    print(f"Student {i+1} Grade: {grade}")                 