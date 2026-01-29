# Course Assignment System - Implementation Guide

## Overview

The routine generator now requires explicit course assignments before generating a timetable. This ensures that routines are created based on the relationships you define between teachers, courses, and sections.

## New Features

### 1. Course Assignment Model
- **Location**: `models.py`
- **Fields**:
  - `course_code`: The course code (e.g., "CS301")
  - `section_name`: The section name (e.g., "CS-A (Morning)")
  - `teacher_short_name`: The teacher's short name (e.g., "Dr.A")
  - `sessions_per_week`: Number of times the course meets per week (1-5)

### 2. Assignment Management Tab
- **Location**: New 7th tab in the GUI titled "⭐ Assign Courses"
- **Position**: Between "Sections" and "Generate Routine" tabs
- **Features**:
  - Add course assignments with dropdown selectors
  - Delete assignments
  - View all current assignments
  - Prevent duplicate assignments

### 3. Updated Routine Generation
- **Requirement**: At least one course assignment must exist
- **Algorithm**: 
  - Processes each course assignment individually
  - Respects teacher availability and load limits
  - Matches classroom types and capacities
  - Detects and prevents scheduling conflicts

## How to Use

### Step 1: Create Sample Data
```bash
python create_sample_data.py
```
This creates 23 sample course assignments across 6 sections.

### Step 2: Run the GUI
```bash
python gui.py
```

### Step 3: Manage Assignments (Optional)
1. Click the "⭐ Assign Courses" tab
2. Select a section, course, and teacher
3. Set sessions per week
4. Click "Add Assignment"
5. View all assignments in the list below

### Step 4: Generate Routine
1. Click the "Generate Routine" tab
2. Click "Generate Routine" button
3. The system will create a schedule based on your assignments

### Step 5: View Timetables
1. Click the "View Timetables" tab
2. Select a section to see its schedule
3. View all courses, teachers, and room assignments

## Sample Assignment Structure

For the "ME L-1/T-2 (Sec C)" section mentioned in the requirements:

```
ME L-1/T-2 (Sec C) → CS301 (Dr.A, 2 sessions/week)
ME L-1/T-2 (Sec C) → CS311 (Mr.H, 2 sessions/week)
ME L-1/T-2 (Sec C) → CS302 (Dr.F, 1 session/week)
ME L-1/T-2 (Sec C) → CS202 (Ms.Z, 1 session/week)
ME L-1/T-2 (Sec C) → CS404 (Dr.M, 1 session/week)
```

## Troubleshooting

### "Please assign courses to sections and teachers first!"
- Go to the "⭐ Assign Courses" tab
- Add at least one course assignment
- Then try generating the routine again

### "Routine generated but missing some courses"
- Check that all required courses have assignments
- Verify teacher availability
- Check for scheduling conflicts

## Data Files

- `data/course_assignments.json` - Stores all course-teacher-section relationships
- Auto-created when you add an assignment via the GUI
- Pre-populated when running `create_sample_data.py`

## Technical Details

### RoutineGenerator Changes
- Now accepts `course_assignments: List[CourseAssignment]` parameter
- Processes assignments sequentially
- Returns error if no assignments defined
- Generates time slots matching course durations

### DataManager Changes
- New methods:
  - `load_course_assignments()` - Load from JSON
  - `save_course_assignments()` - Save to JSON
  - `add_course_assignment(assignment)` - Add with duplicate prevention
  - `delete_course_assignment(assignment)` - Remove assignment

## Example Workflow

```python
from models import CourseAssignment
from data_manager import DataManager
from routine_generator import RoutineGenerator

# Load data
dm = DataManager()
assignments = dm.load_course_assignments()

# Generate routine
generator = RoutineGenerator(
    classrooms=dm.load_classrooms(),
    teachers=dm.load_teachers(),
    courses=dm.load_courses(),
    sections=dm.load_sections(),
    course_assignments=assignments
)
routine = generator.generate()

# Save and view
dm.save_routine(routine)
```

## Questions?

For more information, see:
- `QUICKSTART.md` - Getting started guide
- `README.md` - Full application documentation
- `models.py` - Data structure definitions
- `gui.py` - GUI implementation
