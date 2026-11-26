
# Comprehensive Smart Campus Management Simulation
# Python Case Study
 Name:V.Siva Sambhavi 
Roll number:N26V01A0389  
section:05 
# Student records: (student_id, name, department)
students = []

# Attendance records: [student_id, present_days, total_days]
attendance = []

# Marks records: [student_id, internal_marks, external_marks]
marks = []

# Events: (event_id, event_name, capacity, registered_student_ids)
events = [
    ("E101", "Technical Symposium", 3, []),
    ("E102", "Sports Day", 5, []),
    ("E103", "Cultural Fest", 4, [])
]

# Resources: (resource_id, resource_name, total_quantity, allocations)
# Each allocation is [student_id, quantity]
resources = [
    ("R101", "Projector", 5, []),
    ("R102", "Laptop", 10, []),
    ("R103", "Lab Kit", 8, [])
]


# -------------------------------------------------
# Student Management
# -------------------------------------------------

def find_student(student_id):
    for student in students:
        sid, name, department = student

        if sid == student_id:
            return student

    return None


def add_student():
    student_id = input("Enter student ID: ").strip().upper()

    if student_id == "":
        print("Student ID cannot be empty.")
        return

    if find_student(student_id) is not None:
        print("Student ID already exists.")
        return

    name = input("Enter student name: ").strip()
    department = input("Enter department: ").strip().upper()

    if name == "" or department == "":
        print("Name and department cannot be empty.")
        return

    student = (student_id, name, department)
    students.append(student)

    # Initialize attendance and marks
    attendance.append([student_id, 0, 0])
    marks.append([student_id, 0, 0])

    print("Student added successfully.")


def display_students():
    if len(students) == 0:
        print("No student records available.")
        return

    print("\n--- Student Records ---")

    for student in students:
        student_id, name, department = student

        print("ID:", student_id)
        print("Name:", name)
        print("Department:", department)
        print("----------------------")


# -------------------------------------------------
# Attendance Management
# -------------------------------------------------

def update_attendance():
    student_id = input("Enter student ID: ").strip().upper()

    if find_student(student_id) is None:
        print("Student not found.")
        return

    for record in attendance:
        sid, present_days, total_days = record

        if sid == student_id:
            total_days += 1

            status = input("Present or absent? (P/A): ").strip().upper()

            if status == "P":
                present_days += 1
            elif status != "A":
                print("Invalid attendance status.")
                return

            record[1] = present_days
            record[2] = total_days

            print("Attendance updated successfully.")
            return


def display_attendance():
    if len(attendance) == 0:
        print("No attendance records available.")
        return

    print("\n--- Attendance Report ---")

    for record in attendance:
        student_id, present_days, total_days = record

        if total_days > 0:
            percentage = present_days / total_days * 100
        else:
            percentage = 0

        print(
            student_id,
            "| Present:", present_days,
            "| Total:", total_days,
            "| Percentage:", round(percentage, 2), "%"
            )


# -------------------------------------------------
# Marks Management
# -------------------------------------------------

def update_marks():
    student_id = input("Enter student ID: ").strip().upper()

    if find_student(student_id) is None:
        print("Student not found.")
        return

    try:
        internal = float(input("Enter internal marks (0-40): "))
        external = float(input("Enter external marks (0-60): "))
    except ValueError:
        print("Please enter valid numeric marks.")
        return

    if internal < 0 or internal > 40:
        print("Internal marks must be between 0 and 40.")
        return

    if external < 0 or external > 60:
        print("External marks must be between 0 and 60.")
        return

    for record in marks:
        sid, old_internal, old_external = record

        if sid == student_id:
            record[1] = internal
            record[2] = external

            print("Marks updated successfully.")
            return


def display_marks():
    if len(marks) == 0:
        print("No marks records available.")
        return

    print("\n--- Marks Report ---")

    for record in marks:
        student_id, internal, external = record

        total = internal + external

        if total >= 90:
            grade = "A"
        elif total >= 75:
            grade = "B"
        elif total >= 60:
            grade = "C"
        elif total >= 40:
            grade = "D"
        else:
            grade = "F"

        print(
            student_id,
            "| Internal:", internal,
            "| External:", external,
            "| Total:", total,
            "| Grade:", grade
        )


# -------------------------------------------------
# Event Registration
# -------------------------------------------------

def display_events():
    print("\n--- Campus Events ---")

    for event in events:
        event_id, event_name, capacity, registered = event

        available = capacity - len(registered)

        print(
            event_id,
            "|", event_name,
            "| Capacity:", capacity,
            "| Registered:", len(registered),
            "| Available:", available
        )


def register_event():
    student_id = input("Enter student ID: ").strip().upper()

    if find_student(student_id) is None:
        print("Student not found.")
        return

    display_events()

    event_id = input("Enter event ID: ").strip().upper()

    for event in events:
        eid, event_name, capacity, registered = event

        if eid == event_id:

            if student_id in registered:
                print("Student already registered for this event.")
                return

            if len(registered) >= capacity:
                print("Event is full.")
                return

            registered.append(student_id)

            print("Event registration successful.")
            return

    print("Event not found.")


# -------------------------------------------------
# Resource Allocation
# -------------------------------------------------

def display_resources():
    print("\n--- Campus Resources ---")

    for resource in resources:
        resource_id, resource_name, total, allocations = resource

        allocated = 0

        for allocation in allocations:
            sid, quantity = allocation
            allocated += quantity

        available = total - allocated

        print(
            resource_id,
            "|", resource_name,
            "| Total:", total,
            "| Allocated:", allocated,
            "| Available:", available
        )


def allocate_resource():
    student_id = input("Enter student ID: ").strip().upper()

    if find_student(student_id) is None:
        print("Student not found.")
        return

    display_resources()

    resource_id = input("Enter resource ID: ").strip().upper()

    for resource in resources:
        rid, resource_name, total, allocations = resource

        if rid == resource_id:

            try:
                quantity = int(input("Enter quantity to allocate: "))
            except ValueError:
                print("Enter a valid integer quantity.")
                return

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                return

            allocated = 0

            for allocation in allocations:
                sid, amount = allocation
                allocated += amount

            available = total - allocated

            if quantity > available:
                print("Insufficient resource quantity.")
                print("Available quantity:", available)
                return

            allocations.append([student_id, quantity])

            print("Resource allocated successfully.")
            return

    print("Resource not found.")


# -------------------------------------------------
# Summary Reporting
# -------------------------------------------------

def generate_summary():
    print("\n========== SMART CAMPUS SUMMARY ==========")

    print("Total Students:", len(students))

    total_present = 0
    total_days = 0

    for record in attendance:
        sid, present_days, days = record

        total_present += present_days
        total_days += days

    if total_days > 0:
        overall_attendance = total_present / total_days * 100
    else:
        overall_attendance = 0

    print("Overall Attendance:", round(overall_attendance, 2), "%")

    total_marks = 0

    for record in marks:
        sid, internal, external = record
        total_marks += internal + external

    if len(marks) > 0:
        average_marks = total_marks / len(marks)
    else:
        average_marks = 0

    print("Average Student Marks:", round(average_marks, 2))

    total_registrations = 0

    for event in events:
        event_id, event_name, capacity, registered = event
        total_registrations += len(registered)

    print("Total Event Registrations:", total_registrations)

    print("\nEvent-wise Registration:")

    for event in events:
        event_id, event_name, capacity, registered = event

        print(event_name, ":", len(registered), "/", capacity)

    print("\nResource Utilization:")

    for resource in resources:
        resource_id, resource_name, total, allocations = resource

        allocated = 0

        for allocation in allocations:
            sid, quantity = allocation
            allocated += quantity

        if total > 0:
            utilization = allocated / total * 100
        else:
            utilization = 0

        print(
            resource_name,
            "| Allocated:", allocated,
            "| Total:", total,
            "| Utilization:", round(utilization, 2), "%"
        )

    print("========================================")


# -------------------------------------------------
# Main Menu
# -------------------------------------------------

def main():
    while True:
        print("\n========== SMART CAMPUS MANAGEMENT ==========")
        print("1. Add Student")
        print("2. Display Student Records")
        print("3. Update Attendance")
        print("4. Display Attendance")
        print("5. Update Marks")
        print("6. Display Marks")
        print("7. Display Events")
        print("8. Register for Event")
        print("9. Display Resources")
        print("10. Allocate Resource")
        print("11. Generate Summary Report")
        print("0. Exit")
        print("===========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            update_attendance()

        elif choice == "4":
            display_attendance()

        elif choice == "5":
            update_marks()

        elif choice == "6":
            display_marks()

        elif choice == "7":
            display_events()

        elif choice == "8":
            register_event()

        elif choice == "9":
            display_resources()

        elif choice == "10":
            allocate_resource()

        elif choice == "11":
            generate_summary()

        elif choice == "0":
            print("Thank you for using Smart Campus Management.")
            break

        else:
            print("Invalid choice. Please select a valid menu option.")


# Program execution
if __name__ == "__main__":
    main()
