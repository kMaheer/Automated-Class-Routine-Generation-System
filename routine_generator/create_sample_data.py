"""
Sample Data Generator - Creates example data for demonstration
Run this to populate the application with sample classrooms, teachers, courses, and sections
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models import Classroom, Teacher, Course, Section, TimeSlot, CourseAssignment
from data_manager import DataManager


def create_sample_data():
    """Create and save sample data"""
    print("Creating sample data...")
    
    dm = DataManager()
    
    # Sample Classrooms
    classrooms = [
        Classroom("Room 101", "R101", 50, "theory"),
        Classroom("Room 102", "R102", 50, "theory"),
        Classroom("Room 103", "R103", 60, "theory"),
        Classroom("Lab 201", "L201", 30, "lab"),
        Classroom("Computer Lab 301", "CL301", 25, "computer lab"),
        Classroom("Hall A", "HA", 150, "general classroom"),
    ]
    dm.save_classrooms(classrooms)
    print(f"✓ Created {len(classrooms)} classrooms")
    
    # Sample Teachers
    teachers = [
        Teacher("Dr. Ahmed Hassan", "Dr.A", 5, "Professor", 16, 
                [TimeSlot("09:00", "11:00"), TimeSlot("14:00", "16:00")]),
        Teacher("Dr. Fatima Khan", "Dr.F", 4, "Associate Prof", 18),
        Teacher("Dr. Mohammad Ali", "Dr.M", 3, "Assistant Prof", 20),
        Teacher("Mr. Hassan Ibrahim", "Mr.H", 2, "Lecturer", 22),
        Teacher("Ms. Zainab Ahmed", "Ms.Z", 3, "Assistant Prof", 20),
        Teacher("Mr. Karim Khan", "Mr.K", 1, "Lecturer", 22),
        Teacher("Dr. Sarah Johnson", "Dr.S", 4, "Associate Prof", 18),
        Teacher("Mr. Ahmed Patel", "Mr.P", 2, "Lecturer", 22),
    ]
    dm.save_teachers(teachers)
    print(f"✓ Created {len(teachers)} teachers")
    
    # Sample Courses
    courses = [
        Course("Database Management Systems", "CS301", 3, 2, "theory"),
        Course("Web Development", "CS302", 3, 2, "theory"),
        Course("Data Structures", "CS201", 3, 2, "theory"),
        Course("Operating Systems", "CS401", 3, 2, "theory"),
        Course("Algorithms", "CS202", 3, 1, "theory"),
        Course("Database Lab", "CS311", 2, 2, "lab"),
        Course("Web Development Lab", "CS312", 2, 2, "computer lab"),
        Course("System Administration", "CS403", 3, 1, "theory"),
        Course("Software Engineering", "CS404", 3, 2, "theory"),
        Course("Mobile App Development", "CS405", 3, 2, "computer lab"),
        Course("Artificial Intelligence", "CS501", 3, 2, "theory"),
        Course("Machine Learning", "CS502", 3, 2, "computer lab"),
    ]
    dm.save_courses(courses)
    print(f"✓ Created {len(courses)} courses")
    
    # Sample Sections
    sections = [
        Section("CS-A (Morning)", 40, "R101", 1),
        Section("CS-B (Morning)", 35, "R102", 1),
        Section("CS-C (Afternoon)", 42, "R103", 1),
        Section("CS-D (Afternoon)", 38, "R101", 1),
        Section("IT-A (Morning)", 50, "R102", 2),
        Section("IT-B (Afternoon)", 48, "R103", 2),
    ]
    dm.save_sections(sections)
    print(f"✓ Created {len(sections)} sections")
    
    # Sample Course Assignments (linking teachers to courses for specific sections)
    assignments = [
        # CS-A (Morning) assignments - with some pre-scheduled time slots
        CourseAssignment("CS301", "CS-A (Morning)", "Dr.A", 2, 
                        [("Saturday", TimeSlot.from_slot_name("1st")),
                         ("Monday", TimeSlot.from_slot_name("1st"))]),
        CourseAssignment("CS301", "CS-A (Morning)", "Dr.F", 1),
        CourseAssignment("CS311", "CS-A (Morning)", "Mr.H", 2,
                        [("Sunday", TimeSlot.from_slot_name("3rd")),
                         ("Tuesday", TimeSlot.from_slot_name("3rd"))]),
        CourseAssignment("CS302", "CS-A (Morning)", "Dr.M", 2),
        CourseAssignment("CS202", "CS-A (Morning)", "Ms.Z", 1,
                        [("Wednesday", TimeSlot.from_slot_name("2nd"))]),
        
        # CS-B (Morning) assignments
        CourseAssignment("CS301", "CS-B (Morning)", "Dr.S", 2,
                        [("Saturday", TimeSlot.from_slot_name("2nd")),
                         ("Monday", TimeSlot.from_slot_name("2nd"))]),
        CourseAssignment("CS311", "CS-B (Morning)", "Mr.K", 2),
        CourseAssignment("CS302", "CS-B (Morning)", "Mr.P", 2),
        CourseAssignment("CS202", "CS-B (Morning)", "Dr.A", 1),
        
        # CS-C (Afternoon) assignments
        CourseAssignment("CS401", "CS-C (Afternoon)", "Dr.F", 2,
                        [("Sunday", TimeSlot.from_slot_name("7th")),
                         ("Tuesday", TimeSlot.from_slot_name("7th"))]),
        CourseAssignment("CS312", "CS-C (Afternoon)", "Mr.H", 2),
        CourseAssignment("CS404", "CS-C (Afternoon)", "Dr.M", 2),
        CourseAssignment("CS202", "CS-C (Afternoon)", "Ms.Z", 1),
        
        # CS-D (Afternoon) assignments
        CourseAssignment("CS401", "CS-D (Afternoon)", "Dr.S", 2),
        CourseAssignment("CS312", "CS-D (Afternoon)", "Mr.K", 2),
        CourseAssignment("CS405", "CS-D (Afternoon)", "Mr.P", 2),
        CourseAssignment("CS202", "CS-D (Afternoon)", "Dr.A", 1),
        
        # IT-A (Morning) assignments
        CourseAssignment("CS501", "IT-A (Morning)", "Dr.A", 2),
        CourseAssignment("CS502", "IT-A (Morning)", "Dr.F", 2),
        CourseAssignment("CS401", "IT-A (Morning)", "Dr.M", 1),
        
        # IT-B (Afternoon) assignments
        CourseAssignment("CS501", "IT-B (Afternoon)", "Dr.S", 2),
        CourseAssignment("CS502", "IT-B (Afternoon)", "Mr.H", 2),
        CourseAssignment("CS404", "IT-B (Afternoon)", "Ms.Z", 1),
    ]
    dm.save_course_assignments(assignments)
    print(f"✓ Created {len(assignments)} course assignments")
    
    print("\n✓ Sample data created successfully!")
    print("\nYou can now:")
    print("1. Run the GUI: python gui.py")
    print("2. View and edit course assignments in the '⭐ Assign Courses' tab")
    print("3. Generate a routine")
    print("4. Export to PDF")
    print("5. View timetables")


if __name__ == "__main__":
    create_sample_data()
