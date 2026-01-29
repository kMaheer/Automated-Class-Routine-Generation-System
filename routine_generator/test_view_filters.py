"""
Test script to verify view filters and grid timetable generation for all types
"""

from models import Classroom, Teacher, Course, Section, TimeSlot, CourseAssignment, Routine, RoutineEntry
from data_manager import DataManager

print("Testing View Filters...")
print("=" * 50)

# Load data
dm = DataManager()
classrooms = dm.load_classrooms()
teachers = dm.load_teachers()
courses = dm.load_courses()
sections = dm.load_sections()
assignments = dm.load_course_assignments()
routine = dm.load_routine()

print(f"\n✓ Loaded Data:")
print(f"  - {len(classrooms)} classrooms")
print(f"  - {len(teachers)} teachers")
print(f"  - {len(courses)} courses")
print(f"  - {len(sections)} sections")
print(f"  - {len(routine.entries)} routine entries")

if not routine.entries:
    print("\n⚠ No routine entries found. Please generate a routine first.")
    print("  Run: python main.py → Generate Routine → View tab")
    exit(0)

# Test filtering by each type
print("\n" + "=" * 50)
print("Testing Filter Functions")
print("=" * 50)

# Test Section filter
if sections:
    section = sections[0]
    section_entries = [e for e in routine.entries if e.section_name == section.name]
    print(f"\n1. Section Filter: '{section.name}'")
    print(f"   Found {len(section_entries)} entries")
    if section_entries:
        print(f"   Sample: {section_entries[0].course_code} on {section_entries[0].day} at {section_entries[0].time_slot}")

# Test Teacher filter
if teachers:
    teacher = teachers[0]
    teacher_entries = [e for e in routine.entries if e.teacher_short_name == teacher.short_name]
    print(f"\n2. Teacher Filter: '{teacher.full_name} ({teacher.short_name})'")
    print(f"   Found {len(teacher_entries)} entries")
    if teacher_entries:
        print(f"   Sample: {teacher_entries[0].course_code} for {teacher_entries[0].section_name}")

# Test Classroom filter
if classrooms:
    classroom = classrooms[0]
    classroom_entries = [e for e in routine.entries if e.classroom_code == classroom.short_code]
    print(f"\n3. Classroom Filter: '{classroom.full_name} ({classroom.short_code})'")
    print(f"   Found {len(classroom_entries)} entries")
    if classroom_entries:
        print(f"   Sample: {classroom_entries[0].course_code} on {classroom_entries[0].day}")

# Test Course filter
if courses:
    course = courses[0]
    course_entries = [e for e in routine.entries if e.course_code == course.short_code]
    print(f"\n4. Course Filter: '{course.title} ({course.short_code})'")
    print(f"   Found {len(course_entries)} entries")
    if course_entries:
        print(f"   Sample: Section {course_entries[0].section_name} on {course_entries[0].day}")

# Test grid generation for PDF
print("\n" + "=" * 50)
print("Testing PDF Grid Generation")
print("=" * 50)

from pdf_generator import PDFGenerator

pdf_gen = PDFGenerator(routine, courses, teachers, classrooms, sections)

# Test grid timetable generation
from reportlab.lib.styles import getSampleStyleSheet
heading_style = getSampleStyleSheet()['Heading2']

print("\n✓ Testing grid generation for each type:")

if sections:
    grid_story = pdf_gen._generate_grid_timetable("Section", sections[0].name, heading_style)
    print(f"  - Section grid: {len(grid_story)} elements generated")

if teachers:
    grid_story = pdf_gen._generate_grid_timetable("Teacher", teachers[0].short_name, heading_style, 
                                                   f"{teachers[0].full_name} ({teachers[0].short_name})")
    print(f"  - Teacher grid: {len(grid_story)} elements generated")

if classrooms:
    grid_story = pdf_gen._generate_grid_timetable("Classroom", classrooms[0].short_code, heading_style,
                                                   f"{classrooms[0].full_name} ({classrooms[0].short_code})")
    print(f"  - Classroom grid: {len(grid_story)} elements generated")

if courses:
    grid_story = pdf_gen._generate_grid_timetable("Course", courses[0].short_code, heading_style,
                                                   f"{courses[0].title} ({courses[0].short_code})")
    print(f"  - Course grid: {len(grid_story)} elements generated")

print("\n" + "=" * 50)
print("✓ All filter tests passed!")
print("=" * 50)
print("\nYou can now:")
print("1. Run the GUI: python main.py")
print("2. View tab: Select filter type (Section/Teacher/Classroom/Course)")
print("3. Select item from dropdown")
print("4. Click 'Show Grid' to see visual timetable")
print("5. Export PDF: All grids will be included automatically")
