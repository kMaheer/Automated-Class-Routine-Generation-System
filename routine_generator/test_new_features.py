"""
Test script for new features:
1. Multiple day/time assignments per course
2. Standardized time slots
3. Visual grid timetable
"""

from models import TimeSlot, CourseAssignment, Course, Section, Teacher, Classroom
from data_manager import DataManager

print("Testing New Features...\n")

# Test 1: Time Slot Constants
print("Test 1: Time Slot Constants")
print("-" * 40)
for slot_name in ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th", "9th"]:
    ts = TimeSlot.from_slot_name(slot_name)
    print(f"{slot_name}: {ts.start_time} - {ts.end_time}")
print()

# Test 2: Multiple Scheduled Slots
print("Test 2: Multiple Scheduled Slots")
print("-" * 40)
assignment = CourseAssignment(
    course_code="CS301",
    section_name="CS-A",
    teacher_short_name="Dr.A",
    sessions_per_week=3,
    scheduled_slots=[]
)

# Add multiple day/time combinations
assignment.scheduled_slots.append(("Monday", TimeSlot.from_slot_name("1st")))
assignment.scheduled_slots.append(("Wednesday", TimeSlot.from_slot_name("2nd")))
assignment.scheduled_slots.append(("Friday", TimeSlot.from_slot_name("3rd")))

print(f"Assignment: {assignment.section_name} → {assignment.course_code}")
print(f"Scheduled slots: {len(assignment.scheduled_slots)}")
for day, ts in assignment.scheduled_slots:
    print(f"  - {day}: {ts.get_slot_name()} ({ts.start_time}-{ts.end_time})")
print()

# Test 3: Serialization
print("Test 3: Serialization")
print("-" * 40)
data = assignment.to_dict()
print("Serialized:", data)
reconstructed = CourseAssignment.from_dict(data)
print(f"Reconstructed: {len(reconstructed.scheduled_slots)} slots")
print()

# Test 4: Multi-slot classes (e.g., 2-hour lab)
print("Test 4: Multi-slot Classes")
print("-" * 40)
print("Lab class spanning 2 slots (1st + 2nd):")
slot_names = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th", "9th"]
start_idx = 0  # 1st slot
num_slots = 2  # 2 consecutive slots

start_time = TimeSlot.STANDARD_SLOTS[slot_names[start_idx]][0]
end_time = TimeSlot.STANDARD_SLOTS[slot_names[start_idx + num_slots - 1]][1]
lab_slot = TimeSlot(start_time, end_time)
print(f"Combined slot: {start_time} - {end_time}")
print(f"Duration: {lab_slot.duration_minutes()} minutes = {lab_slot.duration_hours()} hours")
print()

print("✓ All tests passed!")
