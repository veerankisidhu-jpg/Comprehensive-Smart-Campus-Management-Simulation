# Comprehensive-Smart-Campus-Management-Simulation
Name:V.Siva Sambhavi
Roll number:N26V01A0389
section:05
# Comprehensive Smart Campus Management Simulation

## 1. Problem Statement

Educational institutions manage various activities such as student registration, attendance tracking, examination marks, event registration, and resource allocation.

Managing these activities separately can lead to difficulties in maintaining records and preparing reports.

The Comprehensive Smart Campus Management Simulation is a menu-driven Python application that integrates these activities into a single system. It allows users to maintain student information, update attendance and marks, register students for campus events, allocate resources, and generate summary reports.

## 2. Objectives

- To develop a menu-driven campus management application.
- To maintain student records using tuples and lists.
- To record and calculate student attendance.
- To store and evaluate examination marks.
- To manage campus event registrations.
- To allocate available campus resources.
- To generate summary reports.
- To demonstrate Python programming concepts such as loops, conditional statements, strings, lists, nested lists, tuples, and tuple unpacking.

## 3. Software Requirements

- Python 3.x
- Any Python-compatible editor
- Command Prompt, Terminal, or Python IDLE

No external Python libraries are required.

## 4. Assumptions

1. Each student has a unique student ID.
2. Student names and departments cannot be empty.
3. Attendance is recorded one day at a time.
4. Internal marks are between 0 and 40.
5. External marks are between 0 and 60.
6. Students can register for an event only once.
7. Event registration cannot exceed the event capacity.
8. Resources are allocated only when sufficient quantity is available.
9. All records are stored in memory during program execution.
10. Data is reset when the program is restarted.

## 5. Data Structures Used

### Student Records

A tuple stores student information:

`(student_id, name, department)`

Student tuples are stored in a list.

### Attendance Records

A nested list stores attendance information:

`[student_id, present_days, total_days]`

### Marks Records

A nested list stores examination marks:

`[student_id, internal_marks, external_marks]`

### Event Records

Events are stored using tuples:

`(event_id, event_name, capacity, registered_student_ids)`

### Resource Records

Resources are stored using tuples:

`(resource_id, resource_name, total_quantity, allocations)`

Each resource allocation is stored as:

`[student_id, quantity]`

## 6. Algorithm

1. Start the program.
2. Initialize student, attendance, and marks lists.
3. Initialize campus events and resources.
4. Display the main menu.
5. Accept the user's menu choice.
6. Perform the selected operation:
   - Add student.
   - Display student records.
   - Update attendance.
   - Display attendance.
   - Update marks.
   - Display marks.
   - Display events.
   - Register for an event.
   - Display resources.
   - Allocate resources.
   - Generate summary report.
7. Validate user inputs and available capacities.
8. Display the result of the selected operation.
9. Repeat the menu until the user selects Exit.
10. Stop the program.

## 7. Python Concepts Used

| Concept | Application |
|---|---|
| Conditional statements | Menu selection and validation |
| While loop | Repeated menu execution |
| For loop | Traversing records |
| Strings | Student IDs, names, departments |
| Lists | Storing student records |
| Nested lists | Attendance, marks, and allocations |
| Tuples | Student, event, and resource records |
| Tuple unpacking | Extracting values from tuples |
| Functions | Organizing individual operations |
| Exception handling | Handling invalid numeric input |

## 8. How to Run the Program

### Step 1

Save the Python source code as:

`smart_campus.py`

### Step 2

Open Command Prompt or Terminal in the folder containing the file.

### Step 3

Run the following command:

```bash
python smart_campus.py
```

If your system uses the Python launcher on Windows, you can also run:

```bash
py smart_campus.py
```

### Step 4

Select an option from the menu and follow the instructions.

## 9. Sample Test Cases

| Test Case | Input / Operation | Expected Result |
|---|---|---|
| TC01 | Add student ST101 | Student added successfully |
| TC02 | Add ST101 again | Duplicate ID message |
| TC03 | Update attendance for ST101 with P | Attendance updated |
| TC04 | Enter internal marks 35 and external marks 50 | Total marks 85 |
| TC05 | Register ST101 for E101 | Registration successful |
| TC06 | Register ST101 for E101 again | Already registered message |
| TC07 | Allocate 2 laptops to ST101 | Resource allocated |
| TC08 | Allocate more than available quantity | Insufficient quantity message |
| TC09 | Enter invalid menu choice | Invalid choice message |
| TC10 | Select 0 | Program terminates |

## 10. Sample Output

```text
========== SMART CAMPUS MANAGEMENT ==========
1. Add Student
2. Display Student Records
3. Update Attendance
4. Display Attendance
5. Update Marks
6. Display Marks
7. Display Events
8. Register for Event
9. Display Resources
10. Allocate Resource
11. Generate Summary Report
0. Exit
===========================================
Enter your choice: 1

Enter student ID: ST101
Enter student name: Ravi
Enter department: CSE

Student added successfully.
```

Example marks output:

```text
--- Marks Report ---

ST101 | Internal: 35.0 | External: 50.0 | Total: 85.0 | Grade: B
```

Example summary report:

```text
========== SMART CAMPUS SUMMARY ==========
Total Students: 1
Overall Attendance: 100.0 %
Average Student Marks: 85.0
Total Event Registrations: 1

Event-wise Registration:
Technical Symposium : 1 / 3
Sports Day : 0 / 5
Cultural Fest : 0 / 4

Resource Utilization:
Projector | Allocated: 0 | Total: 5 | Utilization: 0.0 %
Laptop | Allocated: 2 | Total: 10 | Utilization: 20.0 %
Lab Kit | Allocated: 0 | Total: 8 | Utilization: 0.0 %
========================================
```

*Note: The sample output assumes the corresponding attendance, marks, event registration, and resource allocation operations have been performed.*

## 11. Conclusion

The Comprehensive Smart Campus Management Simulation demonstrates how Python can be used to develop a basic integrated campus management application.

The program successfully combines student record management, attendance tracking, marks evaluation, event registration, resource allocation, and summary reporting.

It demonstrates the practical application of conditional statements, loops, strings, lists, nested lists, tuples, tuple unpacking, and functions in solving a real-world campus management problem.

The project can be extended in the future by adding file handling, database connectivity, graphical user interfaces, and login authentication.
