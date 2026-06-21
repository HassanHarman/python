# ============================================
# STUDENT GRADE MANAGER
# A real-world Python application
# ============================================

import math

# ============================================
# SECTION 1: DATA STORAGE (Variables & Types)
# ============================================

students = []  # List to store all student records
course_name = "Python Programming 101"
instructor = "Dr. Smith" 
current_year = 2026

# ============================================
# SECTION 2: STRING FUNCTIONS
# ============================================

def format_student_name(first_name, last_name):
    """Format student name with proper capitalization"""
    return f"{first_name.title()} {last_name.title()}"

def generate_student_id(first_name, last_name):
    """Generate unique student ID"""
    first_part = first_name[:3].upper()
    last_part = last_name[:3].upper()
    random_num = len(students) + 1001
    return f"{first_part}{last_part}{random_num}"

# ============================================
# SECTION 3: GRADE CALCULATIONS (Numbers & Math)
# ============================================

def calculate_average(grades):
    """Calculate average of grades using math functions"""
    if not grades:
        return 0.0
    total = sum(grades)
    average = total / len(grades)
    return round(average, 2)  # Using round() function

def calculate_weighted_grade(assignments, exams, final_exam):
    """Calculate weighted final grade"""
    # Weights: Assignments 40%, Exams 30%, Final 30%
    assignment_avg = calculate_average(assignments)
    exam_avg = calculate_average(exams)
    
    weighted_score = (assignment_avg * 0.4) + (exam_avg * 0.3) + (final_exam * 0.3)
    return round(weighted_score, 2)

def get_letter_grade(score):
    """Convert numeric score to letter grade using ternary and conditions"""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

def get_grade_status(score):
    """Determine if student passed using ternary operator"""
    return "PASSED" if score >= 60 else "FAILED"

# ============================================
# SECTION 4: STUDENT MANAGEMENT (Functions)
# ============================================

def add_student(first_name, last_name, assignments=None, exams=None, final_exam=0):
    """Add a new student with optional grades"""
    if assignments is None:
        assignments = []
    if exams is None:
        exams = []
    
    student = {
        "id": generate_student_id(first_name, last_name),
        "name": format_student_name(first_name, last_name),
        "assignments": assignments,
        "exams": exams,
        "final_exam": final_exam,
        "average": calculate_average(assignments + exams + [final_exam]),
        "letter_grade": None,  # Will be calculated later
        "status": None
    }
    
    students.append(student)
    print(f"✅ Student {student['name']} added successfully!")
    return student

def calculate_student_grades(student_id):
    """Calculate all grades for a specific student"""
    # Using comparison operators and logical operators
    student = find_student(student_id)
    
    if student is None:  # Using truthiness check
        print("❌ Student not found!")
        return None
    
    # Get all grades
    all_grades = student["assignments"] + student["exams"] + [student["final_exam"]]
    
    # Calculate average using chained assignment
    avg = calculate_average(all_grades)
    student["average"] = avg
    
    # Determine letter grade and status
    student["letter_grade"] = get_letter_grade(avg)
    student["status"] = get_grade_status(avg)
    
    # Using f-string for formatted output
    print(f"""
    📊 Grades for {student['name']} (ID: {student['id']})
    {'=' * 40}
    Assignments: {student['assignments']}
    Exams: {student['exams']}
    Final Exam: {student['final_exam']}
    Average: {student['average']}
    Letter Grade: {student['letter_grade']}
    Status: {student['status']}
    """)
    
    return student

def find_student(student_id):
    """Find a student by ID using for loop"""
    for student in students:
        if student["id"] == student_id:  # Using equality operator
            return student
    return None

def update_grade(student_id, grade_type, index, new_grade):
    """Update a specific grade with input validation"""
    student = find_student(student_id)
    if not student:  # Using truthiness check
        print("❌ Student not found!")
        return False
    
    # Using comparison operators for validation
    if not (0 <= new_grade <= 100):
        print("❌ Invalid grade! Must be between 0 and 100")
        return False
    
    # Using if-elif-else for grade type
    if grade_type == "assignment":
        if 0 <= index < len(student["assignments"]):
            student["assignments"][index] = new_grade
            print(f"✅ Assignment {index+1} updated to {new_grade}")
            return True
        else:
            print("❌ Invalid assignment index!")
            return False
    elif grade_type == "exam":
        if 0 <= index < len(student["exams"]):
            student["exams"][index] = new_grade
            print(f"✅ Exam {index+1} updated to {new_grade}")
            return True
        else:
            print("❌ Invalid exam index!")
            return False
    elif grade_type == "final":
        student["final_exam"] = new_grade
        print(f"✅ Final exam updated to {new_grade}")
        return True
    else:
        print("❌ Invalid grade type!")
        return False

# ============================================
# SECTION 5: REPORT GENERATION (Loops)
# ============================================

def generate_class_report():
    """Generate comprehensive class report using for loops"""
    if not students:  # Check if list is empty (falsy)
        print("❌ No students in the system!")
        return
    
    print(f"""
    {'=' * 60}
    📋 CLASS REPORT: {course_name}
    Instructor: {instructor}
    Total Students: {len(students)}
    {'=' * 60}
    """)
    
    # Using for loop with range for numbered list
    for index, student in enumerate(students):
        # Calculate grades if not done yet
        if student["letter_grade"] is None:
            calculate_student_grades(student["id"])
        
        # Using f-string with nested formatting
        print(f"{index+1}. {student['name']}")
        print(f"   ID: {student['id']}")
        print(f"   Average: {student['average']}")
        print(f"   Grade: {student['letter_grade']}")
        print(f"   Status: {student['status']}")
        print("-" * 40)
    
    # Statistics using for loop
    calculate_class_statistics()

def calculate_class_statistics():
    """Calculate class statistics using loops and math functions"""
    grades = []
    statuses = {"PASSED": 0, "FAILED": 0}
    
    # Using for loop with string methods
    for student in students:
        if student["average"] is not None:
            grades.append(student["average"])
            status = student["status"].upper()
            statuses[status] = statuses.get(status, 0) + 1
    
    if grades:
        # Using math module functions
        avg_grade = round(sum(grades) / len(grades), 2)
        max_grade = max(grades)
        min_grade = min(grades)
        
        # Using string multiplication for visual effect
        print(f"""
    📊 CLASS STATISTICS
    {'-' * 40}
    Average Grade: {avg_grade}
    Highest Grade: {max_grade}
    Lowest Grade: {min_grade}
    Pass Rate: {math.ceil((statuses['PASSED'] / len(students)) * 100)}%
    """)

# ============================================
# SECTION 6: USER INTERFACE (Input & Interaction)
# ============================================

def get_student_info():
    """Get student information from user input"""
    print("\n📝 Enter Student Information")
    
    # Getting input with validation using while loop
    while True:
        first_name = input("First Name: ").strip()
        if first_name:  # Check if not empty (truthiness)
            break
        print("❌ First name cannot be empty!")
    
    while True:
        last_name = input("Last Name: ").strip()
        if last_name:
            break
        print("❌ Last name cannot be empty!")
    
    # Optional: Add assignment grades
    assignments = []
    print("\nEnter assignment grades (type 'done' when finished):")
    while True:
        grade_input = input(f"Assignment {len(assignments) + 1}: ")
        if grade_input.lower() == "done":  # Using lower() for case-insensitive
            break
        try:
            grade = float(grade_input)
            if 0 <= grade <= 100:
                assignments.append(grade)
            else:
                print("❌ Grade must be between 0 and 100")
        except ValueError:
            print("❌ Invalid input! Please enter a number")
    
    # Optional: Add exam grades
    exams = []
    print("\nEnter exam grades (type 'done' when finished):")
    while True:
        grade_input = input(f"Exam {len(exams) + 1}: ")
        if grade_input.lower() == "done":
            break
        try:
            grade = float(grade_input)
            if 0 <= grade <= 100:
                exams.append(grade)
            else:
                print("❌ Grade must be between 0 and 100")
        except ValueError:
            print("❌ Invalid input! Please enter a number")
    
    # Final exam (using optional parameter)
    while True:
        try:
            final_exam = float(input("Final Exam Grade: "))
            if 0 <= final_exam <= 100:
                break
            print("❌ Grade must be between 0 and 100")
        except ValueError:
            print("❌ Invalid input! Please enter a number")
    
    return first_name, last_name, assignments, exams, final_exam

def interactive_menu():
    """Main interactive menu using while loop"""
    print("""
    🎓 STUDENT GRADE MANAGER
    =========================
    """)
    
    # Using while loop for continuous interaction
    while True:
        print("\n📌 MENU")
        print("1. Add New Student")
        print("2. View All Students")
        print("3. Calculate Student Grades")
        print("4. Update Student Grade")
        print("5. Generate Class Report")
        print("6. Exit")
        
        # Getting user choice with validation
        choice = input("\nSelect option (1-6): ").strip()
        
        # Using if-elif-else with string methods
        if choice == "1":
            # Collect all info and add student
            first, last, assignments, exams, final = get_student_info()
            student = add_student(first, last, assignments, exams, final)
            # Auto-calculate grades for new student
            calculate_student_grades(student["id"])
            
        elif choice == "2":
            if not students:
                print("❌ No students in the system!")
            else:
                print("\n📋 ALL STUDENTS")
                print("-" * 40)
                for student in students:
                    print(f"📚 {student['name']} (ID: {student['id']})")
                    print(f"   Average: {student['average']}")
                    print(f"   Grade: {student['letter_grade']}")
                    print("-" * 40)
                    
        elif choice == "3":
            if not students:
                print("❌ No students in the system!")
            else:
                student_id = input("Enter Student ID: ").upper()
                calculate_student_grades(student_id)
                
        elif choice == "4":
            if not students:
                print("❌ No students in the system!")
            else:
                student_id = input("Enter Student ID: ").upper()
                student = find_student(student_id)
                if student:
                    print(f"\n📝 Editing grades for {student['name']}")
                    print("Grade types: assignment, exam, final")
                    grade_type = input("Grade type: ").lower()
                    
                    if grade_type == "final":
                        index = 0  # Not used for final
                    else:
                        index = int(input("Index (starting from 0): "))
                    
                    new_grade = float(input("New grade (0-100): "))
                    update_grade(student_id, grade_type, index, new_grade)
                    # Recalculate after update
                    calculate_student_grades(student_id)
                else:
                    print("❌ Student not found!")
                    
        elif choice == "5":
            generate_class_report()
            
        elif choice == "6":
            print("👋 Goodbye!")
            # Using break to exit loop
            break
            
        else:
            print("❌ Invalid option! Please choose 1-6")

# ============================================
# SECTION 7: MAIN PROGRAM ENTRY
# ============================================

def main():
    """Main program entry point - demonstrates all concepts"""
    print("🚀 Welcome to Student Grade Manager System!")
    print(f"📚 Course: {course_name}")
    print(f"👨‍🏫 Instructor: {instructor}")
    
    # Demo: Add some sample students
    print("\n📌 Adding sample students...")
    
    add_student("Alice", "Johnson", 
                assignments=[85, 90, 88, 92], 
                exams=[78, 82, 85], 
                final_exam=88)
    
    add_student("Bob", "Smith", 
                assignments=[75, 70, 80, 65], 
                exams=[68, 72, 70], 
                final_exam=72)
    
    add_student("Charlie", "Brown", 
                assignments=[95, 92, 98, 90], 
                exams=[88, 85, 90], 
                final_exam=92)
    
    # Calculate all grades
    print("\n📊 Calculating grades for all students...")
    for student in students:
        calculate_student_grades(student["id"])
    
    # Start interactive menu
    interactive_menu()

# ============================================
# SECTION 8: ADDITIONAL FEATURES (Bonus)
# ============================================

def export_report_to_file(filename="class_report.txt"):
    """Export class report to a file (demonstrates file handling)"""
    with open(filename, "w") as file:
        file.write(f"CLASS REPORT: {course_name}\n")
        file.write(f"Instructor: {instructor}\n")
        file.write("=" * 50 + "\n")
        
        for student in students:
            file.write(f"\nStudent: {student['name']}\n")
            file.write(f"ID: {student['id']}\n")
            file.write(f"Average: {student['average']}\n")
            file.write(f"Grade: {student['letter_grade']}\n")
            file.write(f"Status: {student['status']}\n")
            file.write("-" * 30 + "\n")
    
    print(f"✅ Report exported to {filename}")

# Run the program
if __name__ == "__main__":
    main()
