# Routine Generator - Quick Start Guide

## Installation & Setup

### Step 1: Install Dependencies
```bash
cd routine_generator
pip install -r requirements.txt
```

### Step 2: Start the Application
```bash
python gui.py
```
Or:
```bash
python main.py
```

### Step 3 (Optional): Load Sample Data
If you want to start with pre-populated data:
```bash
python create_sample_data.py
python gui.py
```

---

## Using the Application

### Tab 1: Classrooms Management

**Purpose**: Define all available classrooms/lecture halls

**Steps**:
1. Enter "Full Name" (e.g., "Room 101")
2. Enter "Short Code" (e.g., "R101") - Used in timetables
3. Enter "Capacity" (e.g., 50) - Maximum students
4. Select "Type": theory, lab, computer lab, or general classroom
5. Click "Add Classroom"

**Example Classrooms**:
- Room 101 (R101), Capacity: 50, Type: theory
- Lab 201 (L201), Capacity: 30, Type: lab
- Computer Lab 301 (CL301), Capacity: 25, Type: computer lab

**Tip**: You need at least 2-3 classrooms for reasonable routine generation.

---

### Tab 2: Teachers Management

**Purpose**: Define all instructors with their details

**Steps**:
1. Enter "Full Name" (e.g., "Dr. Ahmed Hassan")
2. Enter "Short Name" (e.g., "Dr.A") - Used in timetables
3. Select "Rank":
   - Professor (16 hours/week)
   - Associate Prof (18 hours/week)
   - Assistant Prof (20 hours/week)
   - Lecturer (22 hours/week)
4. Enter "Seniority Level" (1-10, higher = more senior)
5. Enter "Max Hours/Week" (matching the rank)
6. Click "Add Teacher"

**Important**: 
- Seniority level determines priority in routine generation
- Higher seniority gets preferred time slots first
- Max hours is enforced - teacher won't exceed this load

**Example Teachers**:
- Dr. Ahmed Hassan (Dr.A), Professor, Level: 5, Hours: 16
- Dr. Fatima Khan (Dr.F), Associate Prof, Level: 4, Hours: 18
- Mr. Hassan Ibrahim (Mr.H), Lecturer, Level: 2, Hours: 22

**Tip**: Add at least 3-4 teachers for good distribution.

---

### Tab 3: Courses Management

**Purpose**: Define all courses to be scheduled

**Steps**:
1. Enter "Course Title" (e.g., "Database Systems")
2. Enter "Short Code" (e.g., "CS301") - Used in timetables
3. Enter "Credit Hours" (e.g., 3)
4. Select "Duration (hours)":
   - 1: Single hour class
   - 2: Two-hour class
   - 3: Three-hour class
5. Select "Required Room Type":
   - Any: Can be scheduled in any classroom
   - theory: Must be in theory classroom
   - lab: Must be in lab
   - computer lab: Must be in computer lab
6. Click "Add Course"

**Example Courses**:
- Database Systems (CS301), 3 credit, 2 hours, Any room
- Database Lab (CS311), 2 credit, 2 hours, Lab room
- Web Development (CS302), 3 credit, 1 hour, Any room

**Tip**: Include a mix of 1, 2, and 3-hour courses for variety.

---

### Tab 4: Sections Management

**Purpose**: Define student sections/classes

**Steps**:
1. Enter "Section Name" (e.g., "CS-A")
2. Enter "Number of Students" (e.g., 40)
3. Select "Home Classroom" - Where the section normally sits
4. Enter "Number of Subsections" - If section is divided:
   - 1: Single section (default)
   - 2+: Multiple subsections handled independently
5. Click "Add Section"

**About Subsections**:
- If CS-A has 100 students, divide into CS-A1 (50) and CS-A2 (50)
- Each subsection gets independent schedule
- Prevents overcrowding in classrooms

**Example Sections**:
- CS-A (Morning), 40 students, Home: R101, Subsections: 1
- CS-B (Morning), 35 students, Home: R102, Subsections: 1
- IT-A (Morning), 50 students, Home: R102, Subsections: 2

**Tip**: Ensure you have enough classrooms with capacity for all sections.

---

### Tab 5: Generate Routine

**Purpose**: Automatically create the timetable

**Steps**:
1. Review the "Routine Status" section
2. Click "Generate Routine"
   - System will automatically schedule all classes
   - Respects seniority, teacher loads, and constraints
3. View "Conflicts Detected" if any
4. Click "Export to PDF" to save a professional timetable
5. Share the PDF with stakeholders

**What Happens During Generation**:
- Teachers are sorted by seniority (highest first)
- Each teacher gets assigned courses within their maximum load
- Classrooms are assigned respecting type and capacity
- Conflicts are detected and reported

**Possible Conflicts**:
- **Classroom conflict**: Same room booked twice
- **Teacher conflict**: Teacher assigned to overlapping classes
- **Section conflict**: Section scheduled for overlapping classes
- **Capacity issue**: Too many students for classroom

**Tip**: Few/no conflicts usually means good data and realistic constraints.

---

### Tab 6: View Timetables

**Purpose**: See schedules from different perspectives

**Steps**:
1. Select "View Type":
   - Section: See which classes each section attends
   - Teacher: See which classes each teacher teaches
   - Classroom: See which classes happen in each room
   - Course: See which sections take each course
2. Select the specific item (section/teacher/classroom/course)
3. Click "View"
4. Timetable shows:
   - Day of week
   - Time slot (HH:MM - HH:MM)
   - Class details

**Reading the Timetable**:
```
Monday   09:00 - 10:00   CS-A    CS301   Dr.A    R101
Monday   10:00 - 12:00   CS-B    CS311   Mr.H    L201
Tuesday  14:00 - 16:00   CS-A    CS302   Dr.F    R102
```

**Tip**: Check all perspectives to validate the schedule makes sense.

---

## Practical Example Workflow

### Scenario: Schedule for Small CS Department

**1. Create Classrooms (5 min)**
```
- Room 101: 50 theory
- Room 102: 50 theory
- Lab 201: 30 lab
- CL 301: 25 computer
```

**2. Create Teachers (5 min)**
```
- Dr. Ahmed (Professor, Level 5)
- Dr. Fatima (Assoc Prof, Level 4)
- Mr. Hassan (Lecturer, Level 2)
```

**3. Create Courses (5 min)**
```
- Database (CS301): 2h, any room
- Database Lab (CS311): 2h, lab
- Web Dev (CS302): 1h, any room
- Algorithms (CS201): 1h, any room
```

**4. Create Sections (2 min)**
```
- CS-A: 40 students, R101
- CS-B: 35 students, R102
```

**5. Generate Routine (1 min)**
- Click "Generate Routine"
- Review conflicts
- All classes automatically scheduled

**6. Export PDF (1 min)**
- Click "Export to PDF"
- Save as "CS_Routine_Spring2026.pdf"
- Print and distribute

**Total Time: ~20 minutes**

---

## Best Practices

### DO's ✓
- Add realistic teacher load limits
- Use meaningful short codes (easily recognizable)
- Group similar courses (1h vs 2h vs 3h)
- Test with sample data first
- Export PDF for archival

### DON'Ts ✗
- Don't overbook teachers beyond load limits
- Don't assign more students than classroom capacity
- Don't forget subsections for large groups
- Don't manually edit JSON files (use GUI only)
- Don't use special characters in codes

### Tips for Good Schedules
1. **Balance Load**: Ensure total course hours match total teacher capacity
2. **Varied Timing**: Mix morning and afternoon classes
3. **Room Types**: Match course requirements to classroom types
4. **Free Periods**: Leave some time slots empty for flexibility
5. **Overlap**: Use same classroom for back-to-back classes if possible

---

## Troubleshooting

### Problem: No routine generated
**Solution**: Ensure you have:
- At least 1 classroom
- At least 1 teacher
- At least 1 course
- At least 1 section

### Problem: Many conflicts detected
**Solutions**:
- Add more classrooms
- Reduce student numbers per section
- Add more teachers
- Use subsections for large groups
- Ensure realistic teacher loads

### Problem: Data not saving
**Solution**: Check the `data/` folder exists with proper permissions

### Problem: PDF export fails
**Solution**: 
- Verify reportlab is installed: `pip install reportlab`
- Ensure output folder is writable
- Try a different file location

### Problem: Specific teacher never scheduled
**Solution**: 
- Check teacher load isn't exceeded
- Add more courses matching teacher's expertise
- Reduce other teachers' loads

---

## Advanced Features

### Modifying Teacher Preferred Times
Currently, preferred time slots are partially implemented. To use:
1. Edit `data/teachers.json` manually, OR
2. Modify `gui.py` to add a "Preferred Times" tab

Example JSON:
```json
{
  "full_name": "Dr. Ahmed",
  "preferred_time_slots": [
    {"start_time": "09:00", "end_time": "11:00"},
    {"start_time": "14:00", "end_time": "16:00"}
  ]
}
```

### Bulk Operations
For bulk edits, you can:
1. Export data from `data/` JSON files
2. Edit with spreadsheet software
3. Re-import by replacing JSON files

### Running Tests
```bash
python test_app.py
```

---

## File Structure

```
routine_generator/
├── main.py                 # Entry point
├── gui.py                  # GUI implementation
├── models.py               # Data structures
├── data_manager.py         # File I/O
├── routine_generator.py    # Scheduling logic
├── pdf_generator.py        # PDF export
├── test_app.py            # Test suite
├── create_sample_data.py   # Sample generator
├── requirements.txt        # Dependencies
├── README.md              # Full documentation
├── QUICKSTART.md          # This file
└── data/                   # Auto-created folder
    ├── classrooms.json
    ├── teachers.json
    ├── courses.json
    ├── sections.json
    └── routine.json
```

---

## Questions & Support

### Q: Can I use this for multiple semesters?
A: Yes, generate each semester's routine separately. Data persists between runs.

### Q: Can I handle special cases (blocked times, etc)?
A: Use the subsections feature or modify the `routine_generator.py` algorithm.

### Q: Is it suitable for large universities?
A: Works well for departments (50-200 classes/week). For larger institutions, consider advanced optimization algorithms.

### Q: Can I integrate with my existing system?
A: Yes, all data is in JSON format. You can write scripts to import/export data.

---

## Sample Data

Run this command to load example data:
```bash
python create_sample_data.py
```

This creates:
- 6 sample classrooms
- 8 sample teachers
- 12 sample courses
- 6 sample sections

Perfect for testing and learning the application!

---

**Happy Scheduling! 🎓**
