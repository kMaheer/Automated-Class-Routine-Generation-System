# Automated Class Routine Generator

A comprehensive Python application with GUI for automatically generating class routines/timetables with conflict detection, seniority prioritization, and PDF export capabilities.

## Features

✅ **Complete Routine Management**
- Add, update, and delete classrooms, teachers, courses, and sections
- Support for different classroom types (theory, lab, computer lab, general)
- Assign student sections to classrooms
- Define course requirements and classroom type requirements

✅ **Intelligent Routine Generation**
- Automatic scheduling with seniority-based prioritization
- Conflict detection and reporting:
  - Teacher overlapping assignments
  - Classroom double-booking
  - Section scheduling conflicts
  - Classroom capacity validation
- Support for 1-hour, 2-hour, and 3-hour class slots
- Daily working hours: 8:00 AM to 5:00 PM

✅ **Teacher Management**
- Track seniority levels for prioritization
- Support for teacher ranks: Professor, Associate Prof, Assistant Prof, Lecturer
- Maximum teaching load enforcement per week
- Preferred time slot management (extensible feature)

✅ **Multiple Timetable Views**
- Section-wise timetables
- Teacher-wise timetables
- Classroom-wise timetables
- Course-wise timetables
- Day-wise breakdowns

✅ **Professional PDF Export**
- Generate high-quality PDF documents with ReportLab
- Comprehensive timetables for all entities
- Conflict summary reports
- Professional formatting and styling

✅ **Data Persistence**
- JSON-based file storage
- Automatic data loading and saving
- Support for multiple program executions without data loss

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Navigate to the routine_generator directory:
```bash
cd routine_generator
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install reportlab==4.0.7 PyPDF2==3.0.1
```

## Usage

### Running the Application

```bash
python main.py
```

Or directly:
```bash
python gui.py
```

### Application Workflow

#### 1. **Classrooms Tab**
- Add classrooms with:
  - Full name (e.g., "Room 101")
  - Short code (e.g., "R101")
  - Capacity (number of students)
  - Type (theory, lab, computer lab, general classroom)
- Update or delete existing classrooms

#### 2. **Teachers Tab**
- Add teachers with:
  - Full name
  - Short name (for timetables)
  - Rank (Professor, Associate Prof, Assistant Prof, Lecturer)
  - Seniority level (numeric: higher = more senior)
  - Maximum hours per week
- Teachers are prioritized by seniority during routine generation

#### 3. **Courses Tab**
- Add courses with:
  - Course title
  - Short code
  - Credit hours
  - Required duration (1, 2, or 3 hours)
  - Required room type (optional)

#### 4. **Sections Tab**
- Add student sections with:
  - Section name/code
  - Number of students
  - Home classroom
  - Number of subsections (if needed)

#### 5. **Generate Routine Tab**
- Click "Generate Routine" to create the schedule
- View conflicts detected during generation
- Export to PDF for printing/distribution
- Clear routine if needed

#### 6. **View Timetables Tab**
- Select timetable type (Section, Teacher, Classroom, Course)
- Choose specific entity
- View formatted timetable with day-wise breakdown

## Project Structure

```
routine_generator/
├── main.py                 # Entry point
├── gui.py                  # Tkinter GUI implementation
├── models.py               # Data models and classes
├── data_manager.py         # JSON file handling
├── routine_generator.py    # Scheduling algorithm
├── pdf_generator.py        # PDF export functionality
├── requirements.txt        # Python dependencies
├── data/                   # Auto-created data directory
│   ├── classrooms.json
│   ├── teachers.json
│   ├── courses.json
│   ├── sections.json
│   └── routine.json
└── README.md
```

## File Structure

### models.py
Defines all data structures:
- `TimeSlot`: Represents time periods with overlap detection
- `Classroom`: Classroom entity with capacity and type
- `Teacher`: Teacher entity with rank and seniority
- `Course`: Course entity with duration and type requirements
- `Section`: Student section with home classroom
- `RoutineEntry`: Individual class scheduling entry
- `Routine`: Complete weekly schedule with conflicts

### data_manager.py
Handles all JSON persistence:
- Load/save classrooms, teachers, courses, sections
- Add, update, delete operations
- JSON serialization/deserialization

### routine_generator.py
Core scheduling algorithm:
- Generates feasible routines
- Seniority-based teacher prioritization
- Conflict detection and reporting
- Supports time slot preferences
- Classroom capacity validation
- Generates views for different entities

### pdf_generator.py
Professional PDF creation:
- Section timetables
- Teacher schedules
- Classroom schedules
- Course schedules
- Conflict reports
- Professional formatting

### gui.py
Tkinter user interface:
- 6 main tabs for data management
- Add/Update/Delete operations
- Routine generation controls
- Timetable viewing
- PDF export integration

## Algorithm Details

### Routine Generation Process

1. **Initialization**
   - Load all entities (classrooms, teachers, courses, sections)
   - Generate all possible time slots (8 AM - 5 PM)

2. **Teacher Prioritization**
   - Sort teachers by seniority level (descending)
   - Higher seniority = earlier scheduling

3. **Assignment Loop**
   - For each day and teacher:
     - Find available courses
     - Find suitable classrooms (respecting type and capacity)
     - Check for conflicts
     - Assign if no conflicts detected
     - Enforce maximum teaching load

4. **Conflict Detection**
   - Classroom double-booking
   - Teacher overlapping assignments
   - Section scheduling conflicts
   - Classroom capacity violations

### Data Storage

All data is stored in JSON format in the `data/` directory:
- Each entity type has its own file
- Complete serialization/deserialization
- Compatible with external tools

## Example Workflow

```
1. Start Application
   ↓
2. Add 5 Classrooms
   - Room 101, 102, Lab-1, Lab-2, Hall
   ↓
3. Add 10 Teachers
   - 2 Professors, 3 Associate Profs, 3 Assistant Profs, 2 Lecturers
   ↓
4. Add 15 Courses
   - Mix of 1, 2, and 3 hour courses
   - Some with lab requirements
   ↓
5. Add 6 Student Sections
   - Section A, B, C, D, E, F
   - Different sizes
   ↓
6. Generate Routine
   - System automatically schedules all classes
   - Detects and reports any conflicts
   ↓
7. Review Timetables
   - Check section schedules
   - Check teacher workload
   - Check classroom utilization
   ↓
8. Export to PDF
   - Generate professional PDF
   - Share with stakeholders
```

## Conflict Types

### 1. Classroom Conflict
```
Classroom conflict: R101 on Monday 09:00-10:00 and 10:00-11:00
```
Two classes scheduled in the same room at overlapping times.

### 2. Teacher Conflict
```
Teacher conflict: Dr. Ahmed on Wednesday 14:00-16:00 and 15:30-16:30
```
A teacher scheduled for two classes at the same time.

### 3. Section Conflict
```
Section conflict: Section-A on Tuesday 10:00-11:00 and 10:30-11:30
```
A section scheduled for two classes simultaneously.

### 4. Capacity Conflict
Attempted assignment of more students than classroom capacity.

## PDF Export

The generated PDF includes:
- **Summary**: Total classes and conflicts
- **Section Timetables**: Organized by day
- **Teacher Schedules**: With total hours
- **Classroom Schedules**: Utilization details
- **Course Schedules**: Section assignments
- **Conflict Report**: Complete list of issues

## Limitations & Future Enhancements

### Current Limitations
- Basic greedy assignment algorithm
- No advanced optimization for balanced scheduling
- Preferred time slots not fully implemented

### Future Enhancements
- Advanced constraint satisfaction algorithms
- Genetic algorithms for optimal solutions
- Room balancing and teacher workload optimization
- Student preferences and course selections
- Multi-semester planning
- Resource availability tracking
- Email notifications
- Web-based interface

## Troubleshooting

### No data appears after adding items
- Check that JSON files are created in `data/` directory
- Verify file permissions

### Routine generation fails
- Ensure you have at least:
  - 1 classroom
  - 1 teacher
  - 1 course
  - 1 section
- Check for invalid data (negative numbers, empty fields)

### PDF export fails
- Verify reportlab is installed: `pip install reportlab`
- Check file path permissions
- Ensure output directory exists

### GUI doesn't start
- Verify Python 3.7+ is installed
- Ensure tkinter is available (usually included)
- On Linux, may need: `apt-get install python3-tk`

## Technical Details

### Dependencies
- **tkinter**: GUI framework (built-in with Python)
- **reportlab**: PDF generation
- **PyPDF2**: PDF utilities (optional, included in requirements)
- **json**: Data persistence (built-in)

### Time Complexity
- Data operations: O(n) where n = number of entities
- Routine generation: O(d × t × c × s) where:
  - d = days (5)
  - t = teachers
  - c = courses
  - s = sections

### Space Complexity
- O(n) for all data structures
- Scales linearly with number of entities

## Code Examples

### Adding a Classroom Programmatically
```python
from models import Classroom
from data_manager import DataManager

dm = DataManager()
classroom = Classroom(
    full_name="Room 101",
    short_code="R101",
    capacity=50,
    room_type="theory"
)
classrooms = dm.load_classrooms()
dm.add_classroom(classroom, classrooms)
```

### Generating Routine Programmatically
```python
from routine_generator import RoutineGenerator
from data_manager import DataManager

dm = DataManager()
classrooms = dm.load_classrooms()
teachers = dm.load_teachers()
courses = dm.load_courses()
sections = dm.load_sections()

generator = RoutineGenerator(classrooms, teachers, courses, sections)
routine = generator.generate()

print(f"Classes scheduled: {len(routine.entries)}")
print(f"Conflicts detected: {len(routine.conflicts)}")
```

### Exporting to PDF
```python
from pdf_generator import PDFGenerator
from data_manager import DataManager

dm = DataManager()
routine = dm.load_routine()
courses = dm.load_courses()
teachers = dm.load_teachers()
classrooms = dm.load_classrooms()
sections = dm.load_sections()

pdf_gen = PDFGenerator(routine, courses, teachers, classrooms, sections)
pdf_gen.generate_pdf("timetable.pdf")
```

## Requirements Met

✅ Add multiple classrooms with properties
✅ Add multiple teachers with seniority ranking
✅ Add multiple courses with duration and type requirements
✅ Support 1-5 PM working hours with flexible time slots
✅ Add multiple sections with home classrooms
✅ Support subsections and independent handling
✅ Automatic conflict detection (4 types)
✅ Seniority-based prioritization
✅ Teacher load enforcement by rank
✅ Generate timetables for sections, teachers, classrooms, courses
✅ Support full names and short codes
✅ JSON file storage and retrieval
✅ PDF export functionality

## Author Notes

This application implements a real-world academic scheduling problem using structured programming principles. It demonstrates:
- Object-oriented design patterns
- File I/O and data persistence
- GUI development with Tkinter
- PDF generation with ReportLab
- Algorithm design for constraint satisfaction
- Conflict detection and reporting

The system is flexible and extensible, allowing for future enhancements such as:
- More sophisticated scheduling algorithms
- Database integration
- Web services
- Mobile app integration
- Real-time scheduling updates

## License

This project is provided as-is for educational purposes.

## Support

For issues or questions, please refer to the troubleshooting section or review the code comments for detailed implementation notes.
