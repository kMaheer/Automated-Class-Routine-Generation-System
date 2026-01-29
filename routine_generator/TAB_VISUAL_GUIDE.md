# Visual Guide: "⭐ Assign Courses" Tab

## Tab Location

The GUI window has 7 tabs at the top. The new assignment tab is the 5th one:

```
┌──────────────────────────────────────────────────────┐
│ [Classrooms] [Teachers] [Courses] [Sections]        │
│ [⭐ Assign Courses] [Generate Routine] [View Timetables] │  ← You are here
└──────────────────────────────────────────────────────┘
```

## Tab Layout

When you click the "⭐ Assign Courses" tab, you'll see:

```
┌─────────────────────────────────────────────────────────────┐
│                                                               │
│  ⭐ Assign Courses to Sections and Teachers                 │
│                                                               │
│  IMPORTANT: You must assign courses before generating        │
│  the routine!                                                │
│                                                               │
├─────────────────────────────────────────────────────────────┤
│                 Create Course Assignment                     │
│                                                               │
│  Section:           [▼ CS-A (Morning)                  ]     │
│  Course:            [▼ CS301                           ]     │
│  Teacher:           [▼ Dr.A                            ]     │
│  Sessions/Week:     [2]                                      │
│                                                               │
│  [Add Assignment]  [Delete]                                  │
│                                                               │
├─────────────────────────────────────────────────────────────┤
│                   Course Assignments                         │
│                                                               │
│  CS-A (Morning) → CS301 (Teacher: Dr.A, Sessions: 2)        │
│  CS-A (Morning) → CS301 (Teacher: Dr.F, Sessions: 1)        │
│  CS-A (Morning) → CS311 (Teacher: Mr.H, Sessions: 2)        │
│  CS-A (Morning) → CS302 (Teacher: Dr.M, Sessions: 2)        │
│  CS-A (Morning) → CS202 (Teacher: Ms.Z, Sessions: 1)        │
│  CS-B (Morning) → CS301 (Teacher: Dr.S, Sessions: 2)        │
│  CS-B (Morning) → CS311 (Teacher: Mr.K, Sessions: 2)        │
│  CS-B (Morning) → CS302 (Teacher: Mr.P, Sessions: 2)        │
│  CS-B (Morning) → CS202 (Teacher: Dr.A, Sessions: 1)        │
│  ⬇ (scroll to see more)                                      │
│                                                               │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

## Step-by-Step: Add an Assignment

### 1. Open the "⭐ Assign Courses" Tab
Click on the tab header "⭐ Assign Courses"

### 2. Choose a Section
- Click the "Section" dropdown
- See list: "CS-A (Morning)", "CS-B (Morning)", "CS-C (Afternoon)", etc.
- Select one (e.g., "CS-A (Morning)")

### 3. Choose a Course
- Click the "Course" dropdown
- See list: "CS301", "CS302", "CS201", "CS401", etc.
- Select one (e.g., "CS301")

### 4. Choose a Teacher
- Click the "Teacher" dropdown
- See list: "Dr.A", "Dr.F", "Dr.M", "Mr.H", etc.
- Select one (e.g., "Dr.A")

### 5. Set Sessions per Week
- The "Sessions/Week" field shows a number (default 1)
- Click the up/down arrows to change
- Or type a number (1-5)
- Set to 2 for this example

### 6. Click "Add Assignment"
- Checks for duplicates
- If new: adds to the list
- If duplicate: shows error
- Either way: updates the list below

### 7. View in the List
The assignment appears in the "Course Assignments" section:
```
CS-A (Morning) → CS301 (Teacher: Dr.A, Sessions: 2)
```

## Step-by-Step: Delete an Assignment

### 1. Open the "⭐ Assign Courses" Tab
Already there from adding assignments

### 2. Find the Assignment
Scroll through the "Course Assignments" list
Find the one you want to delete

### 3. Click on It
Click the assignment in the list
It highlights and fills in the input fields above

### 4. Click "Delete"
Press the "Delete" button
The assignment is removed
List updates automatically

## What Each Field Does

| Field | Purpose | Example |
|-------|---------|---------|
| **Section** | Which group of students | "CS-A (Morning)" |
| **Course** | Which subject | "CS301" |
| **Teacher** | Who teaches it | "Dr.A" |
| **Sessions/Week** | How many class periods per week | 2 (Mon & Wed) |

## After Adding Assignments

Once you've added some assignments:

1. Click "Generate Routine" tab
2. Click "Generate Routine" button
3. System creates a schedule using YOUR assignments
4. Go to "View Timetables" tab
5. Select a section
6. See the timetable with your specific courses, teachers, and rooms

## Example Assignments for Different Sections

### For CS-A (Morning)
```
CS301 by Dr.A (2 sessions)
CS301 by Dr.F (1 session)
CS311 by Mr.H (2 sessions)
CS302 by Dr.M (2 sessions)
CS202 by Ms.Z (1 session)
```

### For IT-A (Morning)
```
CS501 by Dr.A (2 sessions)
CS502 by Dr.F (2 sessions)
CS401 by Dr.M (1 session)
```

## Keyboard Shortcuts

- **Tab**: Move between fields
- **Down arrow**: Open dropdown
- **Enter**: Click focused button
- **Delete**: Remove from list (after selecting)

## Tips

💡 **Click and Edit**: Click an assignment to populate the fields, then modify and add it again (adds as new if different)

💡 **Scroll List**: The assignment list scrolls if there are many assignments

💡 **No Duplicates**: If you try to add the same combination twice, you'll get "This assignment already exists!"

💡 **Sessions Matter**: 
- 1 session = once per week
- 2 sessions = twice per week
- 3 sessions = three times per week (max usually 3)

💡 **Save Automatically**: All assignments auto-save to `data/course_assignments.json`

## Troubleshooting

**Problem**: Can't find a course in the dropdown
- Solution: You need to create it in the "Courses" tab first

**Problem**: Can't find a teacher in the dropdown
- Solution: You need to create it in the "Teachers" tab first

**Problem**: Can't find a section in the dropdown
- Solution: You need to create it in the "Sections" tab first

**Problem**: "This assignment already exists!"
- Solution: You already added this exact combination. Delete the old one first or modify the sessions count.

**Problem**: Assignment was added but doesn't appear in list
- Solution: Scroll down in the "Course Assignments" list

## What Happens Next

After you add assignments:

```
Your Assignments in the Tab
         ↓
    (You click "Generate Routine")
         ↓
   Routine Generator
   (uses your assignments)
         ↓
    Routine is created
   (58+ time slots)
         ↓
   (You click "View Timetables")
         ↓
   See the timetable
   (exactly what you wanted!)
```

## Sample Data Preview

The sample data includes assignments like:

```
CS-A (Morning) → CS301 (Dr.A, 2/wk)   Monday, Tuesday
CS-A (Morning) → CS311 (Mr.H, 2/wk)   Wednesday, Thursday
CS-A (Morning) → CS302 (Dr.M, 2/wk)   Monday, Wednesday
CS-A (Morning) → CS202 (Ms.Z, 1/wk)   Friday
```

This creates a nice varied schedule for the section!

---

**Ready to try it?** Run `python gui.py` and click the "⭐ Assign Courses" tab!
