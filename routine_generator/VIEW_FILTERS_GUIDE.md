# View Filters & Grid-Based PDF Export - Feature Documentation

## Overview
The View tab and Export PDF functionality have been enhanced to support viewing and exporting timetables for:

1. **Sections** - See what classes a section has throughout the week
2. **Teachers** - See a teacher's complete weekly schedule
3. **Classrooms** - See when and how a classroom is being used
4. **Courses** - See all sections/times when a course is taught

All views use the same visual grid format matching your timetable image.

---

## View Tab - Filter Options

### How to Use

1. **Open View Tab** in the application
2. **Select Filter Type** from "View By" dropdown:
   - Section
   - Teacher  
   - Classroom
   - Course
3. **Select Item** from the second dropdown (automatically updates based on filter type)
4. **Click "Show Grid"** to display the visual timetable

### What You'll See

#### Grid Format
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

#### Cell Content (varies by filter type)

**When viewing by Section:**
- Course Code
- Classroom
- Teacher (in parentheses)

**When viewing by Teacher:**
- Course Code
- Section Name
- Classroom

**When viewing by Classroom:**
- Course Code
- Section Name
- Teacher (in parentheses)

**When viewing by Course:**
- Section Name
- Classroom
- Teacher (in parentheses)

---

## Export PDF - Grid-Based Timetables

### What's Included

When you export a PDF, it now includes **grid-based timetables** for:

1. **All Sections** - Each section gets its own page with a visual grid
2. **All Teachers** - Each teacher gets a grid showing their full schedule
3. **All Classrooms** - Each classroom gets a grid showing its usage
4. **All Courses** - Each course gets a grid showing all its sections

### Grid Features in PDF

- **Color-coded cells**: Green background for scheduled classes
- **Compact format**: All information in a single grid per page
- **Professional layout**: Matches the visual grid from the View tab
- **Complete coverage**: Every section, teacher, classroom, and course included

### PDF Structure

```
AUTOMATED CLASS ROUTINE
├── Summary (Total classes, conflicts)
├── SECTION TIMETABLES
│   ├── Section 1 (Grid)
│   ├── Section 2 (Grid)
│   └── ...
├── TEACHER TIMETABLES
│   ├── Teacher 1 (Grid)
│   ├── Teacher 2 (Grid)
│   └── ...
├── CLASSROOM TIMETABLES
│   ├── Classroom 1 (Grid)
│   ├── Classroom 2 (Grid)
│   └── ...
├── COURSE TIMETABLES
│   ├── Course 1 (Grid)
│   ├── Course 2 (Grid)
│   └── ...
└── CONFLICTS (if any)
```

---

## Example Use Cases

### Use Case 1: Check Teacher Availability
**Goal:** See if Dr. Ahmed can take on another class

**Steps:**
1. View tab → Select "Teacher" filter
2. Select "Dr. Ahmed Hassan (Dr.A)"
3. Click "Show Grid"
4. **Result:** See all Dr. Ahmed's classes in a weekly grid, identify free slots

### Use Case 2: Optimize Classroom Usage
**Goal:** See if Room 101 is being used efficiently

**Steps:**
1. View tab → Select "Classroom" filter
2. Select "Room 101 (R101)"
3. Click "Show Grid"
4. **Result:** See all classes in Room 101, identify underutilized time slots

### Use Case 3: Check Course Distribution
**Goal:** See how CS301 is distributed across sections

**Steps:**
1. View tab → Select "Course" filter
2. Select "Database Management Systems (CS301)"
3. Click "Show Grid"
4. **Result:** See all sections taking CS301 and their schedules

### Use Case 4: Provide Section Timetable to Students
**Goal:** Give CS-A students their weekly schedule

**Steps:**
1. Generate routine
2. Export to PDF
3. **Result:** PDF includes a grid timetable for CS-A section (and all others)
4. Print or email the relevant page to students

### Use Case 5: Share Teacher Schedules with Faculty
**Goal:** Distribute schedules to all teachers

**Steps:**
1. Export to PDF
2. **Result:** Each teacher has their own page in the PDF showing their complete schedule
3. Extract relevant pages and distribute

---

## Technical Details

### Filter Implementation
- **Dynamic dropdowns**: Item list updates based on selected filter type
- **Smart filtering**: Extracts short names/codes from display text (e.g., "Dr.A" from "Dr. Ahmed Hassan (Dr.A)")
- **Consistent grid**: Same visual format regardless of filter type

### PDF Generation
- **Grid-based tables**: Uses ReportLab Table with custom styling
- **Automatic coloring**: Green cells for scheduled classes, white for empty
- **Compact layout**: 9 time slots × 7 days fits on A4 page
- **Multiple pages**: Each item (section/teacher/classroom/course) gets its own page

### Cell Content Logic
The system intelligently shows relevant information based on what's being filtered:
- If viewing a **section**, you see the course, room, and teacher
- If viewing a **teacher**, you see the course, section, and room
- If viewing a **classroom**, you see the course, section, and teacher
- If viewing a **course**, you see the section, room, and teacher

This ensures you always see the most useful information for your current view.

---

## Comparison: Old vs New

### View Tab

**OLD:**
- ✗ Only section timetables
- ✗ List-based view (by day)
- ✗ No teacher/classroom/course views

**NEW:**
- ✓ Section, teacher, classroom, AND course timetables
- ✓ Visual grid format (like your image)
- ✓ Easy switching between filter types
- ✓ Same grid format for all types

### Export PDF

**OLD:**
- ✗ List-based timetables (grouped by day)
- ✗ Multiple entries per day in list format
- ✗ Harder to see weekly overview

**NEW:**
- ✓ Grid-based timetables (complete week at a glance)
- ✓ Color-coded cells for easy reading
- ✓ Professional format matching standard timetables
- ✓ All 4 types included (sections, teachers, classrooms, courses)

---

## Tips & Best Practices

### Viewing Timetables
1. **Generate routine first** - The View tab requires a generated routine
2. **Use appropriate filter** - Choose the filter type that matches what you want to see
3. **Check for conflicts** - Empty cells might indicate scheduling issues or breaks

### Exporting PDFs
1. **Review before exporting** - Use View tab to check timetables look correct
2. **File naming** - Use descriptive names like "Fall2024_Routine.pdf"
3. **Print specific pages** - Extract individual pages for distribution

### Troubleshooting
- **Grid is empty**: Make sure you've generated a routine first
- **Wrong data showing**: Verify you selected the correct item from dropdown
- **PDF too large**: This is normal with many sections/teachers - each gets a page

---

## Summary

With these enhancements, you now have:

✅ **Complete visibility** - View schedules from any perspective (section/teacher/classroom/course)

✅ **Consistent format** - Same visual grid across all views and PDFs

✅ **Professional output** - Grid-based PDFs matching standard timetable layouts

✅ **Efficient distribution** - Export once, distribute relevant pages to different stakeholders

✅ **Better planning** - Easily identify conflicts, gaps, and optimization opportunities

The visual grid format makes it easy to see the complete weekly schedule at a glance, whether you're viewing on screen or printing to PDF.
