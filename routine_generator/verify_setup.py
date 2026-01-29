"""
Quick test to verify GUI loads without errors
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("Testing imports...")

try:
    from models import Classroom, Teacher, Course, Section, Routine, CourseAssignment
    print("✓ Models imported successfully")
except ImportError as e:
    print(f"✗ Error importing models: {e}")
    sys.exit(1)

try:
    from data_manager import DataManager
    print("✓ DataManager imported successfully")
except ImportError as e:
    print(f"✗ Error importing DataManager: {e}")
    sys.exit(1)

try:
    from routine_generator import RoutineGenerator
    print("✓ RoutineGenerator imported successfully")
except ImportError as e:
    print(f"✗ Error importing RoutineGenerator: {e}")
    sys.exit(1)

try:
    from pdf_generator import PDFGenerator
    print("✓ PDFGenerator imported successfully")
except ImportError as e:
    print(f"✗ Error importing PDFGenerator: {e}")
    sys.exit(1)

# Test that GUI module can be imported (won't create window without display)
try:
    import tkinter as tk
    from gui import RoutineGeneratorGUI
    print("✓ GUI imported successfully")
except ImportError as e:
    print(f"✗ Error importing GUI: {e}")
    sys.exit(1)
except Exception as e:
    print(f"⚠ Warning: {e}")

# Quick data loading test
try:
    dm = DataManager()
    classrooms = dm.load_classrooms()
    teachers = dm.load_teachers()
    courses = dm.load_courses()
    sections = dm.load_sections()
    assignments = dm.load_course_assignments()
    
    print(f"\n✓ Data loading test passed:")
    print(f"  - Classrooms: {len(classrooms)}")
    print(f"  - Teachers: {len(teachers)}")
    print(f"  - Courses: {len(courses)}")
    print(f"  - Sections: {len(sections)}")
    print(f"  - Course Assignments: {len(assignments)}")
except Exception as e:
    print(f"✗ Error loading data: {e}")
    sys.exit(1)

# Test RoutineGenerator with assignments
try:
    generator = RoutineGenerator(classrooms, teachers, courses, sections, 
                                course_assignments=assignments)
    routine = generator.generate()
    print(f"\n✓ Routine generation test passed:")
    print(f"  - Generated {len(routine.entries)} routine entries")
    print(f"  - Using {len(routine.course_assignments)} assignments")
except Exception as e:
    print(f"✗ Error generating routine: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "="*60)
print("✓ All verification tests passed!")
print("✓ Application is ready to run: python gui.py")
print("="*60)
