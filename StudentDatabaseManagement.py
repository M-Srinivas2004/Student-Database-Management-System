# ============================================================================
# STUDENT MANAGEMENT & RESULT SYSTEM
# ============================================================================
# Think of this as a digital school register - it keeps track of students,
# their subjects, marks, and automatically calculates their final grades
# Just like a teacher's grade book, but smarter!

# ============================================================================
# STEP 1: IMPORTING REQUIRED MODULES
# ============================================================================
# The 'json' module is like a filing cabinet - it helps us save our data to a file
# and bring it back when we restart the program
import json

# The 'os' module is like a detective - it checks if our data file already exists
# on the computer before we try to open it
import os

# The 'ast' module is like a translator - it helps us read Python data structures from text files
# This is useful when we want to read data from a .py file that contains Python dictionaries
import ast

# The 'datetime' module helps us add timestamps to our records
# This lets us know when a student was added or updated
from datetime import datetime

# ============================================================================
# STEP 2: DEFINING THE MAIN CLASS
# ============================================================================
# This is like creating a blueprint for our school management system
class StudentManagementSystem:
    """This is like the main office of our school management system"""
    
    # ========================================================================
    # STEP 3: CONSTRUCTOR METHOD - SETTING UP THE SYSTEM
    # ========================================================================
    def __init__(self):
        """Think of this as opening the school office for the day"""
        # This list is like a physical register book where we'll keep
        # all student records. Each student is like a page in this book.
        # We start with an empty list because we haven't added any students yet
        self.students = []
        
        # This is the name of our digital file - like a folder
        # where we keep all student records permanently
        # JSON format is universal and can be read by many programs
        self.data_file = "students_data.json"
        
        # This is the name of the student database file we want to read
        # This is a separate file that contains pre-existing student data
        self.student_db_file = "student Database.py"
        
        # Track when the database was last loaded
        # This helps us know when we last imported data from the external file
        self.last_loaded = None
        
        # When the system starts, we check if we have any old records
        # just like a teacher checking their old grade book
        # This loads data from our JSON file if it exists
        self.load_data()
        
        # Also try to load student data from the student Database.py file
        # This imports any students defined in the external file
        self.load_student_database()
    
    # ========================================================================
    # STEP 3.5: LOADING STUDENT DATA FROM EXTERNAL DATABASE FILE
    # ========================================================================
    def load_student_database(self):
        """Like reading a student's file from the database folder"""
        # Print a header to show we're starting the loading process
        print("\n" + "="*60)
        print("STUDENT DATABASE LOADER")
        print("="*60)
        
        # Check if the student Database.py file exists on the computer
        # We use os.path.exists() which returns True if the file is found
        if os.path.exists(self.student_db_file):
            try:
                # Open and read the file in read mode ('r')
                # The 'with' statement ensures the file is properly closed after reading
                with open(self.student_db_file, 'r') as file:
                    # Read the entire content of the file as a string
                    # This will read everything from the file into memory
                    content = file.read()
                    
                    # Use ast.literal_eval to safely convert the text to a Python dictionary
                    # This is like translating the file content back to Python data
                    # ast.literal_eval is safe because it only evaluates literal structures
                    student_data = ast.literal_eval(content)
                    
                    # Check if we got a dictionary (single student) or a list (multiple students)
                    # isinstance() checks the data type of the variable
                    if isinstance(student_data, dict):
                        # If it's a single student, add them to our list
                        # First, check if student already exists to avoid duplicates
                        exists = False
                        for s in self.students:
                            # Compare roll numbers to find duplicates
                            if s.get('roll_no') == student_data.get('roll_no'):
                                exists = True
                                break
                        if not exists:
                            # Add the student to our list
                            self.students.append(student_data)
                            print(f"[OK] Loaded student: {student_data.get('name', 'Unknown')} (Roll: {student_data.get('roll_no', 'N/A')})")
                        else:
                            print(f"[WARN] Student {student_data.get('name', 'Unknown')} already exists in system")
                    
                    elif isinstance(student_data, list):
                        # If it's a list of students, extend our list
                        # We'll process each student in the list
                        new_count = 0
                        for student in student_data:
                            # Check for duplicates for each student
                            exists = False
                            for s in self.students:
                                if s.get('roll_no') == student.get('roll_no'):
                                    exists = True
                                    break
                            if not exists:
                                # Add each new student to our list
                                self.students.append(student)
                                new_count += 1
                        print(f"[OK] Loaded {new_count} new students from database")
                        if len(student_data) - new_count > 0:
                            print(f"[WARN] {len(student_data) - new_count} students already existed (skipped)")
                    else:
                        print("[ERROR] Unexpected data format in student Database.py")
                        return
                
                # Update last loaded timestamp with current date and time
                # datetime.now() gets the current time, strftime formats it
                self.last_loaded = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                # Save the loaded data to our JSON file to keep everything consistent
                # silent=True means don't show the save message
                self.save_data(silent=True)
                print(f"\nTotal students in system: {len(self.students)}")
                print(f"Last loaded: {self.last_loaded}")
                print("="*60)
                
            except Exception as e:
                # If anything goes wrong, catch the error and display it
                print(f"[ERROR] Error loading student database: {e}")
                print("="*60)
        else:
            # File doesn't exist, inform the user
            print("[INFO] No student Database.py file found. Starting fresh!")
            print("="*60)
    
    # ========================================================================
    # STEP 4: ENROLLING A NEW STUDENT
    # ========================================================================
    def add_student(self):
        """This is like admitting a new student to school"""
        # Print a header to show we're starting the add student process
        print("\n" + "="*60)
        print("ADD NEW STUDENT")
        print("="*60)
        
        # Getting basic info - like filling out an admission form
        # input() gets text from the user
        name = input("Enter student name: ")
        roll_no = input("Enter roll number: ")
        
        # Making sure we don't have two students with the same roll number
        # (Imagine two students having the same ID card!)
        # We loop through all existing students to check for duplicates
        for student in self.students:
            if student['roll_no'] == roll_no:
                print("[ERROR] Oops! A student with this roll number already exists!")
                return  # Exit the function early to prevent duplicate
        
        # Now let's collect their subject marks - like their report card
        # We'll store subjects in a list and marks in another list
        subjects = []  # List to store subject names
        marks = []     # List to store corresponding marks
        
        print("\nEnter subject names and marks (type 'done' to finish):")
        # This is an infinite loop that will continue until we break out of it
        while True:
            # Ask for subject name
            subject = input("  Subject name (or 'done' to finish): ")
            # Check if user wants to finish adding subjects
            if subject.lower() == 'done':
                break  # Exit the loop
            
            try:
                # Ask for marks and convert to float (decimal number)
                mark = float(input(f"  Marks for {subject} (out of 100): "))
                # Validate that marks are between 0 and 100
                if 0 <= mark <= 100:
                    # Add subject and mark to their respective lists
                    subjects.append(subject)
                    marks.append(mark)
                    print(f"  [OK] {subject}: {mark} added")
                else:
                    print("  [ERROR] Marks should be between 0 and 100!")
            except ValueError:
                # If user enters non-numeric data, ValueError is raised
                print("  [ERROR] Please enter a valid number!")
        
        # If no subjects were added, it's like an empty report card - can't save that!
        if not subjects:
            print("\n[ERROR] No subjects added! Student not saved. (At least one subject needed!)")
            return
        
        # Now the math part - calculating total marks and percentage
        # Just like calculating final grades at the end of the term
        # sum() adds up all numbers in a list
        total = sum(marks)
        # Percentage = (total marks / maximum possible marks) * 100
        # Maximum possible marks = number of subjects * 100
        percentage = (total / (len(subjects) * 100)) * 100
        
        # Assigning grades - just like the school's grading policy
        # A+ is like getting a gold star, F means needs improvement
        # We check percentage from highest to lowest
        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        else:
            grade = "F"
        
        # Creating a complete student profile - like a file folder
        # We use a dictionary to store all student information
        student = {
            'name': name,                                          # Student's full name
            'roll_no': roll_no,                                    # Unique roll number
            'subjects': subjects,                                  # List of subjects
            'marks': marks,                                        # List of marks
            'total': total,                                        # Total marks
            'percentage': round(percentage, 2),                   # Percentage rounded to 2 decimals
            'grade': grade,                                        # Assigned grade
            'added_on': datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Timestamp of addition
        }
        
        # Adding the student to our register
        # append() adds the student dictionary to the end of the list
        self.students.append(student)
        
        # Show visual confirmation with all the student's details
        print("\n" + "="*60)
        print("[OK] STUDENT ENROLLED SUCCESSFULLY!")
        print("="*60)
        print(f"Name: {name}")
        print(f"Roll Number: {roll_no}")
        print(f"Percentage: {percentage:.2f}%")
        print(f"Grade: {grade}")
        print(f"Subjects: {', '.join(subjects)}")  # join() combines list items with commas
        print(f"Added on: {student['added_on']}")
        print("="*60)
        
        # Saving immediately - like updating the records right away
        self.save_data()
    
    # ========================================================================
    # STEP 5: DISPLAYING ALL STUDENTS
    # ========================================================================
    def display_all_students(self):
        """Like taking attendance and seeing everyone's progress"""
        # Print a header with a separator line
        print("\n" + "="*80)
        print("ALL STUDENTS RECORDS")
        print("="*80)
        
        # Check if our class is empty - like an empty classroom
        # If the list is empty, there are no students
        if not self.students:
            print("[INFO] No students found in the system! (Time to admit some students!)")
            return  # Exit the function early
        
        # Show total count of students
        print(f"Total Students: {len(self.students)}")  # len() returns the number of items in list
        if self.last_loaded:
            print(f"Database last loaded: {self.last_loaded}")
        print("-"*80)
        
        # Creating a nice table - like a clean report card list
        # The numbers after < specify the width of each column
        print(f"{'Roll No':<12} {'Name':<15} {'Subjects':<20} {'Total':<8} {'%':<8} {'Grade':<6}")
        print("-"*80)
        
        # Going through each student's details
        # This loop iterates over every student in the list
        for student in self.students:
            # Making the subject list look nice
            # join() combines all subjects into a single string separated by commas
            subjects_str = ", ".join(student['subjects'])
            # Printing out their report in columns
            # f-strings allow us to embed variables in strings
            print(f"{student['roll_no']:<12} {student['name']:<15} {subjects_str:<20} {student['total']:<8} {student['percentage']:<8} {student['grade']:<6}")
        
        print("="*80)
        
        # Show grade distribution summary
        self.show_grade_distribution()
    
    # ========================================================================
    # STEP 5.5: SHOWING GRADE DISTRIBUTION
    # ========================================================================
    def show_grade_distribution(self):
        """Show a visual bar chart of grade distribution"""
        # Check if there are any students to analyze
        if not self.students:
            return  # Exit if no students
        
        # Print header for grade distribution section
        print("\nGRADE DISTRIBUTION")
        print("-"*40)
        
        # Initialize counters for each grade
        # This creates a dictionary with all grades set to 0
        grade_counts = {'A+': 0, 'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
        
        # Count how many students have each grade
        for student in self.students:
            # Increment the count for this student's grade
            grade_counts[student['grade']] += 1
        
        # Find the maximum count to scale the bars
        max_count = max(grade_counts.values()) if grade_counts.values() else 1
        
        # Create and print visual bars for each grade
        for grade, count in grade_counts.items():
            if count > 0:  # Only show grades that exist
                # Calculate bar length proportional to count
                bar_length = int((count / max_count) * 20) if max_count > 0 else 0
                bar = "#" * bar_length  # Create the bar using # characters
                print(f"  {grade}: {bar} ({count})")  # Show grade, bar, and count
        
        print("="*80)
    
    # ========================================================================
    # STEP 6: SEARCHING FOR A STUDENT
    # ========================================================================
    def search_student(self):
        """Like looking up a student in the school directory"""
        # Print header
        print("\n" + "="*60)
        print("SEARCH STUDENT")
        print("="*60)
        
        # Get roll number to search for
        roll_no = input("Enter roll number to search: ")
        
        # Flipping through the register to find the student
        # We loop through all students to find a match
        for student in self.students:
            # Check if this student's roll number matches what we're looking for
            if student['roll_no'] == roll_no:
                # Found the student! Display their full profile
                print("\n" + "="*60)
                print("[OK] STUDENT FOUND!")
                print("="*60)
                print(f"Name: {student['name']}")
                print(f"Roll Number: {student['roll_no']}")
                print(f"Added on: {student.get('added_on', 'N/A')}")
                print("-"*40)
                print("Subject-wise Marks:")
                # Loop through each subject and mark
                for i, subject in enumerate(student['subjects']):
                    # Create a visual progress bar for each subject
                    mark = student['marks'][i]  # Get the mark for this subject
                    # Calculate bar length based on mark percentage
                    bar_length = int((mark / 100) * 20)
                    # Create bar with # for filled and . for empty
                    bar = "#" * bar_length + "." * (20 - bar_length)
                    # Print subject, mark, and progress bar
                    print(f"  {subject:<15}: {mark:>3}% {bar}")
                print("-"*40)
                print(f"Total Marks: {student['total']}")
                print(f"Percentage: {student['percentage']}%")
                print(f"Grade: {student['grade']}")
                print("="*60)
                return  # Exit the function after finding the student
        
        # If we can't find them - like a student who's not in our class
        print("\n[ERROR] Student not found! (Check the roll number and try again)")
    
    # ========================================================================
    # STEP 7: UPDATING STUDENT INFORMATION
    # ========================================================================
    def update_student(self):
        """Like correcting a student's record or updating their grades"""
        # Print header
        print("\n" + "="*60)
        print("UPDATE STUDENT DETAILS")
        print("="*60)
        
        # Get roll number of student to update
        roll_no = input("Enter roll number of student to update: ")
        
        # Looking for the student we want to update
        for student in self.students:
            if student['roll_no'] == roll_no:
                # Found the student, show update options
                print(f"\nUpdating details for: {student['name']}")
                print("-"*40)
                print("1. Update name")
                print("2. Update marks")
                print("3. Update both")
                print("-"*40)
                
                # Get user's choice
                choice = input("Enter your choice (1-3): ")
                
                # Handle different update options
                if choice == '1':
                    # Update only the name
                    new_name = input("Enter new name: ")
                    student['name'] = new_name  # Change the name
                    student['updated_on'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    print("[OK] Name updated successfully!")
                
                elif choice == '2':
                    # Update only marks
                    self.update_marks(student)
                
                elif choice == '3':
                    # Update both name and marks
                    new_name = input("Enter new name: ")
                    student['name'] = new_name
                    self.update_marks(student)
                
                else:
                    print("[ERROR] Invalid choice! (Please choose 1, 2, or 3)")
                
                # Saving right after updating - like updating the records
                self.save_data()
                return  # Exit the function after updating
        
        # If student not found
        print("[ERROR] Student not found! (Double-check that roll number)")
    
    # ========================================================================
    # STEP 8: UPDATING MARKS SPECIFICALLY
    # ========================================================================
    def update_marks(self, student):
        """Like correcting grades on a report card"""
        # This is a helper method that updates marks for a student
        # It's called from update_student()
        
        print("\nUpdating marks:")
        print("-"*40)
        
        # Loop through each subject and its index
        for i, subject in enumerate(student['subjects']):
            # Show current marks
            print(f"  Current marks for {subject}: {student['marks'][i]}%")
            try:
                # Ask for new marks
                new_mark = float(input(f"  Enter new marks for {subject} (or -1 to skip): "))
                # Validate the input
                if new_mark >= 0 and new_mark <= 100:
                    # Update the mark at this index
                    student['marks'][i] = new_mark
                    print(f"  [OK] {subject} updated to {new_mark}%")
                elif new_mark == -1:
                    # -1 means skip this subject
                    print(f"  [SKIP] Skipped {subject}")
                    continue  # Go to next subject
                else:
                    print("  [ERROR] Marks should be between 0 and 100!")
            except ValueError:
                print("  [ERROR] Invalid input! (Please enter a number)")
        
        # Recalculating everything - like a fresh grade calculation
        # Update total marks
        student['total'] = sum(student['marks'])
        # Recalculate percentage
        student['percentage'] = round((student['total'] / (len(student['subjects']) * 100)) * 100, 2)
        
        # Re-assigning grade based on new marks
        if student['percentage'] >= 90:
            student['grade'] = "A+"
        elif student['percentage'] >= 80:
            student['grade'] = "A"
        elif student['percentage'] >= 70:
            student['grade'] = "B"
        elif student['percentage'] >= 60:
            student['grade'] = "C"
        elif student['percentage'] >= 50:
            student['grade'] = "D"
        else:
            student['grade'] = "F"
        
        # Add timestamp for when the update happened
        student['updated_on'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Show confirmation with new results
        print("\n" + "="*40)
        print("[OK] MARKS UPDATED SUCCESSFULLY!")
        print(f"New Percentage: {student['percentage']}%")
        print(f"New Grade: {student['grade']}")
        print("="*40)
    
    # ========================================================================
    # STEP 9: DELETING A STUDENT
    # ========================================================================
    def delete_student(self):
        """Like withdrawing a student from school"""
        # Print header
        print("\n" + "="*60)
        print("DELETE STUDENT")
        print("="*60)
        
        # Get roll number of student to delete
        roll_no = input("Enter roll number to delete: ")
        
        # Finding the student to delete
        # enumerate() gives us both the index and the student
        for i, student in enumerate(self.students):
            if student['roll_no'] == roll_no:
                # Show student info before deletion for confirmation
                print("\n" + "-"*40)
                print(f"Student to delete: {student['name']}")
                print(f"Roll Number: {student['roll_no']}")
                print(f"Percentage: {student['percentage']}%")
                print("-"*40)
                
                # Ask for confirmation to prevent accidental deletion
                confirm = input(f"\nAre you sure you want to delete {student['name']}? (y/n): ")
                if confirm.lower() == 'y':
                    # Delete the student using the index
                    # del removes the item at the specified index
                    del self.students[i]
                    print("\n[OK] Student deleted successfully!")
                    self.save_data()  # Save changes
                else:
                    print("\n[INFO] Deletion cancelled!")
                return  # Exit the function after handling
        
        # If student not found
        print("\n[ERROR] Student not found! (Can't delete someone who's not here)")
    
    # ========================================================================
    # STEP 10: SHOWING CLASS STATISTICS
    # ========================================================================
    def show_statistics(self):
        """Like giving a summary report of the whole class performance"""
        # Print header
        print("\n" + "="*60)
        print("SYSTEM STATISTICS")
        print("="*60)
        
        # Check if there are any students
        if not self.students:
            print("[INFO] No students in the system! (Nothing to analyze yet)")
            return
        
        # Let's see how many students we have
        total_students = len(self.students)
        print(f"Total Students: {total_students}")
        
        # Calculate average performance - like the class average
        # We add up all percentages using a generator expression
        total_percentage = sum(s['percentage'] for s in self.students)
        avg_percentage = total_percentage / total_students
        print(f"Average Percentage: {round(avg_percentage, 2)}%")
        
        # Find the class topper using max()
        # The key parameter tells max which value to compare
        top_student = max(self.students, key=lambda s: s['percentage'])
        print(f"Top Student: {top_student['name']} ({top_student['percentage']}%)")
        
        # Find who needs extra help using min()
        lowest_student = min(self.students, key=lambda s: s['percentage'])
        print(f"Needs Support: {lowest_student['name']} ({lowest_student['percentage']}%)")
        
        # Show grade distribution with visual bar chart
        self.show_grade_distribution()
        
        # Show performance range
        print("\nPERFORMANCE RANGE")
        print("-"*40)
        # Create a list of all percentages
        percentages = [s['percentage'] for s in self.students]
        print(f"  Highest: {max(percentages):.2f}%")
        print(f"  Lowest: {min(percentages):.2f}%")
        print(f"  Range: {max(percentages) - min(percentages):.2f}%")
        
        # Count how many students are above and below average
        above_avg = sum(1 for s in self.students if s['percentage'] >= avg_percentage)
        below_avg = total_students - above_avg
        print(f"\n  Above Average: {above_avg} students")
        print(f"  Below Average: {below_avg} students")
        
        print("="*60)
    
    # ========================================================================
    # STEP 11: SAVING DATA TO FILE
    # ========================================================================
    def save_data(self, silent=False):
        """Like putting all files away in a cabinet for safekeeping"""
        try:
            # Open the file in write mode ('w')
            # This will create the file if it doesn't exist, or overwrite it if it does
            with open(self.data_file, 'w') as file:
                # Converting our data to JSON format - like translating to a universal language
                # indent=4 makes the JSON file human-readable with indentation
                json.dump(self.students, file, indent=4)
            # Show success message unless silent mode is on
            if not silent:
                print("[OK] Data saved successfully! (Your records are safe)")
        except Exception as e:
            # If anything goes wrong with saving, show error
            print(f"[ERROR] Error saving data: {e} (Oops! Something went wrong with saving)")
    
    # ========================================================================
    # STEP 12: LOADING DATA FROM FILE
    # ========================================================================
    def load_data(self):
        """Like opening the file cabinet and getting yesterday's records"""
        # Check if the data file exists on the computer
        if os.path.exists(self.data_file):
            try:
                # Open the file in read mode ('r')
                with open(self.data_file, 'r') as file:
                    # Converting JSON back to Python data - like translating back
                    # json.load() reads JSON data and converts it to Python objects
                    self.students = json.load(file)
                print("[OK] Data loaded successfully! (Welcome back to our records)")
            except Exception as e:
                # If there's an error reading the file
                print(f"[ERROR] Error loading data: {e} (Hmm, the file might be corrupted)")
                # Reset to empty list to prevent errors
                self.students = []
        else:
            # File doesn't exist, start fresh
            print("[INFO] No previous data found. Starting fresh! (A new school year begins!)")

# ============================================================================
# STEP 13: MAIN PROGRAM - THE FRONT DESK
# ============================================================================
def main():
    """This runs the whole system - like opening the school office for the day"""
    # Creating our system - like setting up the office
    # This creates an instance of our StudentManagementSystem class
    system = StudentManagementSystem()
    
    # This keeps the program running until the user decides to exit
    # Think of it as the school office being open for business
    while True:
        # Showing the menu - like a reception desk with options
        print("\n" + "="*60)
        print("STUDENT MANAGEMENT & RESULT SYSTEM")
        print("="*60)
        print("  1. Add Student (Enroll a new student)")
        print("  2. Display All Students (Show the whole class)")
        print("  3. Search Student (Find a specific student)")
        print("  4. Update Student (Correct or change details)")
        print("  5. Delete Student (Remove a student)")
        print("  6. Show Statistics (See class performance summary)")
        print("  7. Reload Student Database (Re-read student Database.py file)")
        print("  8. View Database Info (See current database status)")
        print("  9. Exit (Close the school office for the day)")
        print("="*60)
        
        # Asking what the user wants to do
        # input() gets the user's choice as a string
        choice = input("Enter your choice (1-9): ")
        
        # Helping the user with what they chose
        # This is like a decision tree - we check what the user wants and do it
        if choice == '1':
            # Call the add_student method
            system.add_student()
        elif choice == '2':
            # Call the display_all_students method
            system.display_all_students()
        elif choice == '3':
            # Call the search_student method
            system.search_student()
        elif choice == '4':
            # Call the update_student method
            system.update_student()
        elif choice == '5':
            # Call the delete_student method
            system.delete_student()
        elif choice == '6':
            # Call the show_statistics method
            system.show_statistics()
        elif choice == '7':
            # Reload the student database file
            print("\n" + "="*60)
            print("RELOADING STUDENT DATABASE")
            print("="*60)
            system.load_student_database()
        elif choice == '8':
            # Show database information
            print("\n" + "="*60)
            print("DATABASE INFORMATION")
            print("="*60)
            print(f"Data File: {system.data_file}")
            print(f"Database File: {system.student_db_file}")
            print(f"Total Students: {len(system.students)}")
            if system.last_loaded:
                print(f"Last Loaded: {system.last_loaded}")
            print(f"File exists: {'Yes' if os.path.exists(system.student_db_file) else 'No'}")
            print("="*60)
        elif choice == '9':
            # Exit the program
            print("\n" + "="*60)
            print("Thank you for using Student Management System!")
            print(f"Final Student Count: {len(system.students)}")
            print(f"Session ended at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print("="*60)
            print("Goodbye! (Closing the office for the day)")
            break  # Exit the while loop and end the program
        else:
            # Invalid choice - show error message
            print("[ERROR] Invalid choice! Please enter a number between 1 and 9.")
        
        # Taking a moment before showing the menu again
        # This pauses the program and waits for the user to press Enter
        input("\nPress Enter to continue...")

# ============================================================================
# STEP 14: STARTING EVERYTHING UP
# ============================================================================
# This makes sure the program runs only when we directly run this file
# Think of this as the "Open for Business" sign
# When Python runs a file, it sets __name__ to "__main__" for the main file
# If this file is imported by another file, __name__ will be different
if __name__ == "__main__":
    main()  # Call the main function to start the program
