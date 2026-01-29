# Routine Generator - Advanced Configuration Guide

## System Configuration

### Working Hours Configuration

To modify working hours, edit `routine_generator.py`:

```python
# Current (Line 11):
WORKING_HOURS = ("08:00", "17:00")  # 8 AM to 5 PM

# Change to your preferred hours:
WORKING_HOURS = ("08:30", "16:30")  # 8:30 AM to 4:30 PM
```

### Teacher Load by Rank

Default teacher loads (hours per week):

```python
# In routine_generator.py (Line 14-19):
TEACHER_LOADS = {
    "Professor": 16,
    "Associate Prof": 18,
    "Assistant Prof": 20,
    "Lecturer": 22
}
```

To customize:
```python
TEACHER_LOADS = {
    "Professor": 14,
    "Associate Prof": 16,
    "Assistant Prof": 18,
    "Lecturer": 20
}
```

### Time Slot Configuration

Available durations in `routine_generator.py` (Line 53):

```python
# Current:
for duration in [1, 2, 3]:  # 1, 2, and 3-hour slots

# To add 4-hour slots (less common):
for duration in [1, 2, 3, 4]:
```

### Days of Week

To modify working days in `routine_generator.py` (Line 10):

```python
# Current (5-day week):
DAYS_OF_WEEK = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

# For 6-day week:
DAYS_OF_WEEK = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

# For 4-day week:
DAYS_OF_WEEK = ["Monday", "Tuesday", "Wednesday", "Thursday"]
```

---

## Data Directory Configuration

### Change Data Storage Location

Edit `data_manager.py` when creating DataManager:

```python
# Current (gui.py, Line 27):
self.data_manager = DataManager()  # Uses 'data/' folder

# To customize:
self.data_manager = DataManager("my_data_folder")
# Or absolute path:
self.data_manager = DataManager("C:/university/schedules")
```

### Backup Data

```bash
# Copy entire data folder
cp -r routine_generator/data routine_generator/data_backup_2026-01-28
```

### Export All Data as JSON

```python
from data_manager import DataManager
import json

dm = DataManager()
all_data = {
    "classrooms": [c.to_dict() for c in dm.load_classrooms()],
    "teachers": [t.to_dict() for t in dm.load_teachers()],
    "courses": [c.to_dict() for c in dm.load_courses()],
    "sections": [s.to_dict() for s in dm.load_sections()],
}

with open("backup.json", "w") as f:
    json.dump(all_data, f, indent=2)
```

---

## Routine Generation Customization

### Modify Priority Algorithm

Edit `routine_generator.py` `generate()` method (Line 76):

```python
# Current: Sort by seniority descending
sorted_teachers = sorted(self.teachers, 
                        key=lambda t: t.seniority_level, 
                        reverse=True)

# Alternative: Sort by rank then seniority
rank_priority = {"Professor": 4, "Associate Prof": 3, 
                "Assistant Prof": 2, "Lecturer": 1}
sorted_teachers = sorted(self.teachers,
                        key=lambda t: (rank_priority.get(t.rank, 0), 
                                      t.seniority_level),
                        reverse=True)

# Alternative: Round-robin (no priority)
import random
sorted_teachers = self.teachers.copy()
random.shuffle(sorted_teachers)
```

### Add Constraint Priorities

Modify `_find_suitable_classroom()` in `routine_generator.py`:

```python
# Add preference for specific classroom types
def _find_suitable_classroom(self, section, course, day, time_slot):
    # Priority order: home classroom → required type → any suitable
    
    # First: Try home classroom
    home = next((c for c in self.classrooms 
                if c.short_code == section.home_classroom_code), None)
    
    # Second: Required type
    if not home:
        required = [c for c in self.classrooms
                   if c.room_type == course.required_room_type]
    
    # Third: Any available
    # ... etc
```

### Add Maximum Classes Per Day

Add this to teacher assignment:

```python
# In generate() method, track daily assignments
daily_teacher_classes = {}  # {day: {teacher: count}}

# Before assigning:
max_per_day = 3  # Maximum 3 classes per day
if daily_teacher_classes.get(day, {}).get(teacher.short_name, 0) >= max_per_day:
    continue  # Skip if already has 3 classes
```

---

## GUI Customization

### Change Window Title and Size

Edit `gui.py` Line 19-20:

```python
# Current:
self.root.title("Automated Class Routine Generator")
self.root.geometry("1000x700")

# Change to:
self.root.title("MY UNIVERSITY - Timetable Manager")
self.root.geometry("1200x800")
```

### Change Colors and Themes

```python
# Add style at the beginning of create_widgets():
style = ttk.Style()
style.theme_use('clam')  # Options: 'default', 'alt', 'clam', 'classic'

# Or create custom colors:
style.configure('Title.TLabel', font=('Arial', 16, 'bold'))
style.configure('Header.TLabel', background='#003366')
```

### Add Application Icon

```python
# Add after creating root window:
try:
    icon = tk.PhotoImage(file='icon.png')
    self.root.iconphoto(False, icon)
except:
    pass
```

### Customize Button Styles

```python
# In create_classrooms_tab(), modify button:
ttk.Button(button_frame, text="Add Classroom", 
          command=self.add_classroom,
          width=20).pack(side=tk.LEFT, padx=5)
```

---

## PDF Customization

### Change PDF Orientation/Size

Edit `pdf_generator.py` Line 12:

```python
# Current: A4 portrait
doc = SimpleDocTemplate(file_path, pagesize=A4)

# Options:
from reportlab.lib.pagesizes import letter, A3, A4, legal

# A3 (larger):
doc = SimpleDocTemplate(file_path, pagesize=A3)

# Landscape:
from reportlab.lib.pagesizes import landscape
doc = SimpleDocTemplate(file_path, pagesize=landscape(A4))
```

### Change PDF Colors

Edit `pdf_generator.py` around line 27-35:

```python
# Current header color:
('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),

# Change to:
('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#FF6600')),  # Orange

# Or use standard colors:
colors.blue, colors.green, colors.red, colors.purple
```

### Add Custom Header/Footer

```python
# In generate_pdf(), after creating story:
from reportlab.platypus import PageTemplate, Frame

class CustomPageTemplate(PageTemplate):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
    
    def afterDrawPage(self, canvas, doc):
        canvas.setFont("Helvetica", 9)
        canvas.drawString(0.5*inch, 0.5*inch, 
                         f"Page {doc.page}")
        canvas.drawString(5*inch, 0.5*inch, 
                         f"{datetime.now().strftime('%Y-%m-%d')}")
```

### Add Institution Logo

```python
from reportlab.platypus import Image

# In generate_pdf(), add to story:
try:
    logo = Image('logo.png', width=1*inch, height=1*inch)
    story.append(logo)
except:
    pass
```

---

## Performance Optimization

### For Large Datasets

If handling 100+ teachers/courses:

```python
# In routine_generator.py, limit search space:
# Instead of checking all courses for each teacher:
teacher_courses = {
    "Dr.A": ["CS301", "CS302"],  # Pre-assigned courses
    "Dr.F": ["CS401", "CS402"],
}

# Then in generate():
for course_code in teacher_courses.get(teacher.short_name, []):
    course = next(c for c in self.courses 
                 if c.short_code == course_code)
    # ... assign course
```

### Cache Classroom Availability

```python
# Instead of checking every time:
classroom_available = {}  # {(room, day, hour): True/False}

# Pre-compute:
for day in self.DAYS_OF_WEEK:
    for hour in range(8, 17):
        for room in self.classrooms:
            key = (room.short_code, day, hour)
            classroom_available[key] = True

# Then check in O(1):
if classroom_available.get((room_code, day, hour_slot)):
    # Assign
```

---

## Database Integration (Advanced)

### Switch to SQLite

Replace `data_manager.py` with SQLite version:

```python
import sqlite3

class SQLiteDataManager:
    def __init__(self, db_name="routine.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_tables()
    
    def create_tables(self):
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS classrooms (
                id INTEGER PRIMARY KEY,
                full_name TEXT,
                short_code TEXT UNIQUE,
                capacity INTEGER,
                room_type TEXT
            )
        ''')
        # ... more tables
        self.conn.commit()
    
    def load_classrooms(self):
        cursor = self.conn.execute('SELECT * FROM classrooms')
        return [Classroom(*row[1:]) for row in cursor.fetchall()]
```

### Connect to MySQL

```python
import mysql.connector

class MySQLDataManager:
    def __init__(self, host, user, password, database):
        self.conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        self.cursor = self.conn.cursor()
```

---

## Logging and Debugging

### Add Application Logging

```python
import logging

# At the top of gui.py:
logging.basicConfig(
    filename='routine_generator.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# In methods:
logging.info(f"Classroom added: {classroom.short_code}")
logging.error(f"Failed to load data: {error}")
```

### Print Debug Information

```python
# In routine_generator.py generate():
debug = True
if debug:
    print(f"Scheduling {len(self.teachers)} teachers")
    print(f"Total courses: {len(self.courses)}")
    print(f"Days to schedule: {self.DAYS_OF_WEEK}")
```

---

## Extension Ideas

### Email Integration

```python
import smtplib

def send_schedule_email(teacher_email, timetable):
    # Convert timetable to string
    # Send via SMTP
    pass
```

### Web Interface

```python
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/timetable/<section>')
def view_timetable(section):
    # Return HTML timetable
    pass
```

### Mobile App Integration

```python
# Expose API endpoints
@app.route('/api/sections')
def api_sections():
    return [s.to_dict() for s in sections]
```

---

## Troubleshooting Configuration

### Debug Conflict Detection

```python
# In routine_generator.py _detect_all_conflicts():
verbose = True
for conflict in conflicts:
    if verbose:
        print(f"CONFLICT: {conflict}")
        # Add visualization
```

### Performance Profiling

```python
import cProfile

# Profile routine generation:
cProfile.run('generator.generate()')
# Shows which functions take most time
```

### Memory Usage Monitoring

```python
import tracemalloc

tracemalloc.start()
# Run routine generation
current, peak = tracemalloc.get_traced_memory()
print(f"Current: {current / 1024 / 1024:.2f} MB")
print(f"Peak: {peak / 1024 / 1024:.2f} MB")
```

---

## Version Control

### Initialize Git Repository

```bash
cd routine_generator
git init
git add .
git commit -m "Initial commit: Routine Generator v1.0"
git tag v1.0
```

### Create .gitignore

```
# .gitignore
__pycache__/
*.pyc
*.pyo
data/
.DS_Store
*.log
```

---

## Deployment Considerations

### Create Executable (Windows)

```bash
pip install pyinstaller
pyinstaller --onefile --windowed gui.py
# Creates routine_generator.exe
```

### Create Executable (macOS)

```bash
pyinstaller --onefile gui.py
# Creates app in dist/
```

### Linux Distribution

```bash
# Create setup.py for pip installation
pip install -e .
```

---

## Configuration Best Practices

1. **Use Version Control**: Track changes to code
2. **Document Changes**: Comment any customizations
3. **Test After Changes**: Run test_app.py after modifications
4. **Backup Data**: Regularly backup the `data/` folder
5. **Monitor Performance**: Profile if adding large datasets
6. **Validate Input**: Add checks for user inputs
7. **Log Operations**: Enable logging for debugging

---

## Support for Customization

For major customizations:
1. Create a backup of the original code
2. Make changes incrementally
3. Test each change thoroughly
4. Document what you modified
5. Keep original for reference

---

**Configuration Complete!** 🔧

Your routine generator is now configured and ready for advanced usage.
