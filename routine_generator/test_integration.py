"""
Integration test - Verify that routine generation works with course assignments
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models import CourseAssignment
from data_manager import DataManager
from routine_generator import RoutineGenerator

def test_routine_generation_with_assignments():
    """Test that routine generation works with course assignments"""
    print("Testing routine generation with course assignments...\n")
    
    dm = DataManager()
    
    # Load all data
    classrooms = dm.load_classrooms()
    teachers = dm.load_teachers()
    courses = dm.load_courses()
    sections = dm.load_sections()
    assignments = dm.load_course_assignments()
    
    print(f"✓ Loaded {len(classrooms)} classrooms")
    print(f"✓ Loaded {len(teachers)} teachers")
    print(f"✓ Loaded {len(courses)} courses")
    print(f"✓ Loaded {len(sections)} sections")
    print(f"✓ Loaded {len(assignments)} course assignments\n")
    
    # Test 1: Generate routine with assignments
    print("Test 1: Generate routine with course assignments")
    try:
        generator = RoutineGenerator(classrooms, teachers, courses, sections, 
                                    course_assignments=assignments)
        routine = generator.generate()
        print(f"✓ Routine generated successfully!")
        print(f"  - Total entries: {len(routine.entries)}")
        print(f"  - Course assignments in routine: {len(routine.course_assignments)}\n")
    except Exception as e:
        print(f"✗ Error: {e}\n")
        return False
    
    # Test 2: Verify entries match assignments
    print("Test 2: Verify routine entries match assignments")
    assigned_courses = set((a.course_code, a.section_name) for a in assignments)
    routine_courses = set((e.course_code, e.section_name) for e in routine.entries)
    
    print(f"  - Assigned course-section pairs: {len(assigned_courses)}")
    print(f"  - Routine course-section pairs: {len(routine_courses)}")
    
    if routine_courses.issubset(assigned_courses):
        print("✓ All routine entries match assigned courses\n")
    else:
        print("✗ Some routine entries don't match assignments\n")
        unmatched = routine_courses - assigned_courses
        print(f"  Unmatched: {unmatched}\n")
    
    # Test 3: Check specific section timetable
    print("Test 3: Check specific section timetable (CS-A Morning)")
    cs_a_entries = [e for e in routine.entries if e.section_name == "CS-A (Morning)"]
    print(f"  - Total slots for CS-A: {len(cs_a_entries)}")
    
    if cs_a_entries:
        print("  - Sample entries:")
        for entry in cs_a_entries[:5]:
            print(f"    • {entry.day} {entry.time_slot.start_time}-{entry.time_slot.end_time}: "
                  f"{entry.course_code} ({entry.teacher_short_name}) in {entry.classroom_code}")
        print()
    
    # Test 4: DataManager save/load roundtrip
    print("Test 4: Test routine persistence")
    dm.save_routine(routine)
    loaded_routine = dm.load_routine()
    
    if len(loaded_routine.entries) == len(routine.entries):
        print(f"✓ Routine persisted and loaded correctly ({len(loaded_routine.entries)} entries)\n")
    else:
        print(f"✗ Routine entries mismatch after save/load\n")
        return False
    
    print("=" * 60)
    print("✓ All integration tests passed!")
    print("=" * 60)
    return True

if __name__ == "__main__":
    test_routine_generation_with_assignments()
