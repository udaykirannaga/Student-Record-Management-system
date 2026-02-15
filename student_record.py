# Function to add a new student to the file
def add_student():
    # Taking input from the user for student details
    student_id = int(input("Enter Id :"))
    student_name = input("Enter name :")
    student_marks = int(input("Enter marks :"))

    # Open the file in append mode ('a') to add new data at the end
    # Using 'with' automatically closes the file after writing
    with open("students_data.txt", 'a') as student_data:
        # Write student details in the file separated by commas
        # Add '\n' at the end to move to next line for next student
        student_data.write(f"{student_id},{student_name},{student_marks}\n")

    # Inform the user that the student was added successfully
    print("Student Added Successfully")


# Function to view all student records
def view_student_record():
    try:
        # Open the file in read mode
        with open("students_data.txt", 'r') as read_data:
            # Read all the data in the file
            data = read_data.read()

            # Check if file is empty
            if data.strip() == "":
                print("No records \n")
            else:
                # Print table headers
                print("\n--- Student Records ---")
                print("ID\tName\tMarks")
                print("-" * 25)

                # Loop through each line in the file
                for line in data.splitlines():
                    student_id, student_name, student_marks = line.split(",")
                    # Print student details in table format
                    print(f"{student_id}\t{student_name}\t{student_marks}")
                print()
    except FileNotFoundError:
        # If file does not exist, inform the user
        print("No Records")


# Function to search for a student by ID
def search_student():
    # Ask user for the ID to search
    student_id_search = int(input("Enter id to search :"))
    found = False

    try:
        # Open the file in read mode
        with open("students_data.txt", "r") as f:
            # Loop through each line in the file
            for line in f:
                student_id, student_name, student_marks = line.strip().split(",")
                # Compare with user input (convert file ID to string)
                if student_id == str(student_id_search):
                    print("\nStudent Found:")
                    print(f"ID: {student_id}, Name: {student_name}, Marks: {student_marks}\n")
                    found = True
                    break

        # If student ID not found
        if not found:
            print("Student Not Found!\n")

    except FileNotFoundError:
        # If file does not exist
        print("No records found.\n")


# Function to delete a student record by ID
def delete_student():
    # Ask user for the ID to delete
    student_delete = input("Enter ID to delete: ")
    found = False

    try:
        # Read all lines from file
        with open("students_data.txt", "r") as f:
            lines = f.readlines()

        # Open file in write mode to overwrite data
        with open("students_data.txt", "w") as f:
            for line in lines:
                student_id, student_name, student_marks = line.strip().split(",")
                # Write only lines that do NOT match the ID to delete
                if student_id != student_delete:
                    f.write(line)
                else:
                    found = True

        if found:
            print("Student Deleted Successfully!\n")
        else:
            print("Student Not Found!\n")

    except FileNotFoundError:
        # If file does not exist
        print("No records found.\n")


# Main menu loop
while True:
    # Print options for the user
    print("1.Add student")
    print("2.View Student record")
    print("3.Search Student")
    print("4.Delete student")
    print("5.Exit program")

    # Take user's choice
    choice = input("Enter your choice :")

    # Execute the function based on user input
    if choice == "1":
        add_student()
    elif choice == "2":
        view_student_record()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Exiting program")
        break
    else:
        # If user enters invalid choice
        print("Invalid choice! Try Again!...")

