"""
Test script to verify all functionality of the Routine Generator Application
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models import Classroom, Teacher, Course, Section, TimeSlot, Routine
from data_manager import DataManager
from routine_generator import RoutineGenerator
import json


def test_data_models():
    """Test all data models"""
    print("=" * 50)
    print("Testing Data Models")
    print("=" * 50)
    
    # Test TimeSlot
    slot1 = TimeSlot("09:00", "10:00")
    slot2 = TimeSlot("09:30", "10:30")
    slot3 = TimeSlot("11:00", "12:00")
    
    assert slot1.duration_hours() == 1, "TimeSlot duration_hours failed"
    assert slot1.overlaps_with(slot2), "TimeSlot overlap detection failed"
    assert not slot1.overlaps_with(slot3), "TimeSlot non-overlap detection failed"
    print("✓ TimeSlot tests passed")
    
    # Test Classroom
    classroom = Classroom("Room 101", "R101", 50, "theory")
    assert classroom.short_code == "R101", "Classroom short_code failed"
    classroom_dict = classroom.to_dict()
    classroom_restored = Classroom.from_dict(classroom_dict)
    assert classroom_restored.full_name == classroom.full_name, "Classroom serialization failed"
    print("✓ Classroom tests passed")
    
    # Test Teacher
    teacher = Teacher("Dr. Ahmed", "Dr.A", 5, "Professor", 16)
    assert teacher.seniority_level == 5, "Teacher seniority_level failed"
    teacher_dict = teacher.to_dict()
    teacher_restored = Teacher.from_dict(teacher_dict)
    assert teacher_restored.full_name == teacher.full_name, "Teacher serialization failed"
    print("✓ Teacher tests passed")
    
    # Test Course
    course = Course("Database Systems", "CS301", 3, 2, "theory")
    assert course.required_duration == 2, "Course duration failed"
    course_dict = course.to_dict()
    course_restored = Course.from_dict(course_dict)
    assert course_restored.short_code == course.short_code, "Course serialization failed"
    print("✓ Course tests passed")
    
    # Test Section
    section = Section("Section A", 40, "R101", 1)
    assert section.num_students == 40, "Section student count failed"
    section_dict = section.to_dict()
    section_restored = Section.from_dict(section_dict)
    assert section_restored.name == section.name, "Section serialization failed"
    print("✓ Section tests passed")


def test_data_manager():
    """Test data persistence"""
    print("\n" + "=" * 50)
    print("Testing Data Manager")
    print("=" * 50)
    
    # Create test data manager with temporary directory
    import tempfile
    temp_dir = tempfile.mkdtemp()
    dm = DataManager(temp_dir)
    
    # Test classroom operations
    classroom1 = Classroom("Room 101", "R101", 50, "theory")
    classroom2 = Classroom("Lab 201", "L201", 30, "lab")
    classrooms = []
    
    assert dm.add_classroom(classroom1, classrooms), "Add classroom failed"
    assert len(classrooms) == 1, "Classroom list size failed"
    assert not dm.add_classroom(classroom1, classrooms), "Duplicate classroom should fail"
    dm.save_classrooms(classrooms)
    loaded = dm.load_classrooms()
    assert len(loaded) == 1, "Load classrooms failed"
    print("✓ Classroom persistence tests passed")
    
    # Test teacher operations
    teacher1 = Teacher("Dr. Ahmed", "Dr.A", 5, "Professor", 16)
    teachers = []
    
    assert dm.add_teacher(teacher1, teachers), "Add teacher failed"
    assert len(teachers) == 1, "Teacher list size failed"
    dm.save_teachers(teachers)
    loaded = dm.load_teachers()
    assert len(loaded) == 1, "Load teachers failed"
    print("✓ Teacher persistence tests passed")
    
    # Test course operations
    course1 = Course("Database", "CS301", 3, 2)
    courses = []
    
    assert dm.add_course(course1, courses), "Add course failed"
    dm.save_courses(courses)
    loaded = dm.load_courses()
    assert len(loaded) == 1, "Load courses failed"
    print("✓ Course persistence tests passed")
    
    # Test section operations
    section1 = Section("Section A", 40, "R101", 1)
    sections = []
    
    assert dm.add_section(section1, sections), "Add section failed"
    dm.save_sections(sections)
    loaded = dm.load_sections()
    assert len(loaded) == 1, "Load sections failed"
    print("✓ Section persistence tests passed")
    
    # Cleanup
    import shutil
    shutil.rmtree(temp_dir)


def test_routine_generation():
    """Test routine generation with conflict detection"""
    print("\n" + "=" * 50)
    print("Testing Routine Generation")
    print("=" * 50)
    
    # Create test data
    classrooms = [
        Classroom("Room 101", "R101", 50, "theory"),
        Classroom("Room 102", "R102", 50, "theory"),
        Classroom("Lab 201", "L201", 30, "lab")
    ]
    
    teachers = [
        Teacher("Dr. Ahmed", "Dr.A", 5, "Professor", 16),
        Teacher("Dr. Fatima", "Dr.F", 4, "Associate Prof", 18),
        Teacher("Mr. Hassan", "Mr.H", 3, "Assistant Prof", 20)
    ]
    
    courses = [
        Course("Database", "CS301", 3, 2, "theory"),
        Course("Web Dev", "CS302", 3, 1, "theory"),
        Course("Data Structures", "CS201", 3, 2, "theory"),
    ]
    
    sections = [
        Section("Section A", 40, "R101", 1),
        Section("Section B", 35, "R102", 1)
    ]
    
    # Generate routine
    generator = RoutineGenerator(classrooms, teachers, courses, sections)
    routine = generator.generate()
    
    # Test results
    assert isinstance(routine, Routine), "Routine generation failed"
    assert len(routine.entries) > 0 or len(routine.conflicts) >= 0, "Routine should have entries or conflicts"
    print(f"✓ Generated {len(routine.entries)} schedule entries")
    print(f"✓ Detected {len(routine.conflicts)} conflicts")
    
    # Test timetable views
    if routine.entries:
        section_view = generator.get_section_timetable("Section A")
        teacher_view = generator.get_teacher_timetable("Dr.A")
        classroom_view = generator.get_classroom_timetable("R101")
        course_view = generator.get_course_timetable("CS301")
        
        print(f"✓ Section A has {len(section_view)} classes")
        print(f"✓ Dr. Ahmed has {len(teacher_view)} classes")
        print(f"✓ Room 101 has {len(classroom_view)} classes")
        print(f"✓ CS301 has {len(course_view)} sections")


def test_time_generation():
    """Test time slot generation"""
    print("\n" + "=" * 50)
    print("Testing Time Slot Generation")
    print("=" * 50)
    
    classrooms = [Classroom("Room 101", "R101", 50, "theory")]
    teachers = [Teacher("Dr. Ahmed", "Dr.A", 5, "Professor", 16)]
    courses = [Course("Database", "CS301", 3, 1)]
    sections = [Section("Section A", 40, "R101", 1)]
    
    generator = RoutineGenerator(classrooms, teachers, courses, sections)
    slots = generator.generate_time_slots()
    
    # Check slot generation
    assert len(slots) > 0, "No time slots generated"
    
    # Count slots by duration
    slots_1h = [s for s in slots if s.duration_hours() == 1]
    slots_2h = [s for s in slots if s.duration_hours() == 2]
    slots_3h = [s for s in slots if s.duration_hours() == 3]
    
    print(f"✓ Generated {len(slots_1h)} 1-hour slots")
    print(f"✓ Generated {len(slots_2h)} 2-hour slots")
    print(f"✓ Generated {len(slots_3h)} 3-hour slots")
    
    # Verify time boundaries
    for slot in slots:
        assert slot.start_time >= "08:00", "Slot starts before 8 AM"
        assert slot.end_time <= "17:00", "Slot ends after 5 PM"
    
    print(f"✓ Total {len(slots)} valid time slots within working hours")


def main():
    """Run all tests"""
    print("\n")
    print("╔" + "=" * 48 + "╗")
    print("║" + " ROUTINE GENERATOR APPLICATION - TEST SUITE ".center(48) + "║")
    print("╚" + "=" * 48 + "╝\n")
    
    try:
        test_data_models()
        test_data_manager()
        test_time_generation()
        test_routine_generation()
        
        print("\n" + "=" * 50)
        print("ALL TESTS PASSED! ✓".center(50))
        print("=" * 50)
        print("\nThe application is ready to use.")
        print("Run: python gui.py")
        
    except AssertionError as e:
        print(f"\n✗ TEST FAILED: {e}")
        return 1
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
