# New Features Guide - Multiple Time Slots & Visual Grid

## Overview
Three major improvements have been implemented:

1. **Multiple Time Slots per Assignment** - Assign the same course to multiple days/times per week
2. **Standardized Time Slots** - Use predefined time slots (1st through 9th) instead of free-form entry
3. **Visual Grid Timetable** - View timetables in a grid format matching the standard layout

---

## Feature 1: Multiple Time Slots

### What's New
Previously, you could only assign ONE day/time to each course assignment. Now you can assign MULTIPLE day/time combinations for the same teacher-course-section.

### Example
For "CS301 taught by Dr.A to CS-A section":
- **Old Way**: Could only assign Monday 8:00-8:50 OR Wednesday 9:00-9:50
- **New Way**: Can assign BOTH Monday 8:00-8:50 AND Wednesday 9:00-9:50 AND Friday 10:00-10:50

### How to Use
1. Go to **⭐ Assign Courses** tab
2. Select an existing assignment from the list
3. Use the **Time Slots** section on the right:
   - Select a day from the dropdown
   - Select a time slot (1st through 9th)
   - Set duration (1-3 slots for multi-hour labs)
   - Click **Add Slot**
4. Repeat to add more time slots for the same assignment
5. Click **Remove Slot** to delete unwanted time slots

### Display
- Assignments with scheduled slots show "X sessions/week" in the list
- Selected assignment shows all its time slots in the slots listbox
- Slots display as: "Day: Slot (Time Range)"

---

## Feature 2: Standardized Time Slots

### Time Slot Schedule
Instead of entering custom times, select from 9 standardized slots:

| Slot | Time Range | Description |
|------|------------|-------------|
| **1st** | 8:00 - 8:50 | First period |
| **2nd** | 9:00 - 9:50 | Second period |
| **3rd** | 10:00 - 10:50 | Third period |
| **4th** | 11:00 - 11:50 | Fourth period |
| **5th** | 12:00 - 12:50 | Fifth period |
| **6th** | 1:00 - 1:30 | **Break** (30 min) |
| **7th** | 2:00 - 2:50 | Sixth period |
| **8th** | 3:00 - 3:50 | Seventh period |
| **9th** | 4:00 - 4:50 | Eighth period |

### Multi-Slot Classes
For lab classes or longer sessions, you can select duration:
- **1 slot** = 50 minutes (standard theory class)
- **2 slots** = 1 hour 50 minutes (most lab classes)
- **3 slots** = 2 hours 50 minutes (extended labs)

Example: Select "1st" with duration "2" to create a lab from 8:00-9:50 (covers 1st and 2nd slots)

---

## Feature 3: Visual Grid Timetable

### New View Tab
The **View** tab now displays a visual grid timetable matching the standard format:

```
        | 1st | 2nd | 3rd | 4th | 5th | 6th | 7th | 8th | 9th |
--------+-----+-----+-----+-----+-----+-----+-----+-----+-----+
 Sa     |     |     |     |     |     |     |     |     |     |
 Su     |     |     |     |     |     |     |     |     |     |
 Mo     |     |     |     |     |     |     |     |     |     |
 Tu     |     |     |     |     |     |     |     |     |     |
 We     |     |     |     |     |     |     |     |     |     |
 Th     |     |     |     |     |     |     |     |     |     |
 Fr     |     |     |     |     |     |     |     |     |     |
```

### What's Displayed
Each cell shows:
- **Course code** (e.g., CS301)
- **Classroom** (e.g., R101)
- **Teacher** (e.g., Dr.A)

Green-colored cells indicate scheduled classes.

### How to Use
1. Generate a routine first
2. Go to **View** tab
3. Select a section from the dropdown
4. The grid displays that section's weekly schedule
5. Scroll to see all days and time slots

---

## Complete Workflow Example

### Step 1: Add Course Assignment
1. Go to **⭐ Assign Courses** tab
2. Select Course: **CS301 (Database Management Systems)**
3. Select Section: **CS-A (Morning)**
4. Select Teacher: **Dr.A**
5. Sessions per week: **3**
6. Click **Add Assignment**

### Step 2: Add Time Slots
1. Select the assignment you just created
2. Add first slot:
   - Day: **Monday**
   - Slot: **1st (8:00-8:50)**
   - Duration: **1**
   - Click **Add Slot**
3. Add second slot:
   - Day: **Wednesday**
   - Slot: **2nd (9:00-9:50)**
   - Duration: **1**
   - Click **Add Slot**
4. Add third slot:
   - Day: **Friday**
   - Slot: **3rd (10:00-10:50)**
   - Duration: **1**
   - Click **Add Slot**

### Step 3: Generate Routine
1. Click **Generate Routine** button
2. The system will:
   - Schedule CS301 for CS-A at the exact times you specified
   - Assign classroom R101 (CS-A's default room)
   - Auto-schedule other courses around your manual assignments

### Step 4: View Visual Grid
1. Go to **View** tab
2. Select **CS-A (Morning)**
3. See the grid with:
   - Monday 1st: CS301 | R101 | Dr.A
   - Wednesday 2nd: CS301 | R101 | Dr.A
   - Friday 3rd: CS301 | R101 | Dr.A

---

## Sample Data

Run `python create_sample_data.py` to create sample data that demonstrates these features. Some assignments include pre-scheduled time slots.

---

## Technical Details

### Data Structure Changes
- `CourseAssignment.scheduled_slots` is now a list of (day, TimeSlot) tuples
- Each assignment can have 0 or more scheduled slots
- Unscheduled assignments (empty list) are auto-scheduled by the routine generator

### Backward Compatibility
- Existing assignments without time slots still work
- The generator auto-schedules any assignment with no scheduled_slots

### Serialization
All data is saved to JSON files with the new format. The system handles:
- Multiple slots per assignment
- TimeSlot objects with start/end times
- Backward compatibility with old data

---

## Testing

Run `python test_new_features.py` to verify:
- ✓ All 9 time slot constants work correctly
- ✓ Multiple slots can be added to assignments
- ✓ Serialization/deserialization preserves all data
- ✓ Multi-slot classes (labs) work correctly

---

## Troubleshooting

**Q: My assignments don't show time slots**
- A: You need to select an assignment first, then use the Time Slots section to add slots

**Q: Can I change a time slot after adding it?**
- A: Yes, select the slot in the listbox and click Remove Slot, then add the correct one

**Q: What if I don't add any time slots?**
- A: The routine generator will automatically schedule the class at available times

**Q: The visual grid is empty**
- A: Make sure you've generated a routine first and selected a section

**Q: Can one teacher teach multiple sections at the same time?**
- A: No, the routine generator prevents scheduling conflicts for teachers and classrooms

---

## Summary

These features give you complete control over your timetable:
- **Flexible scheduling** - Assign classes to specific days and times
- **Multiple sessions** - One course can meet multiple times per week at different times
- **Visual clarity** - See the complete week at a glance in grid format
- **Standardization** - Consistent time slots across all classes

Enjoy your improved routine generator!
