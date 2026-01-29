"""
Tkinter GUI for the Routine Generator Application
Complete interface for managing classrooms, teachers, courses, sections, and generating routines
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
from typing import List
from models import Classroom, Teacher, Course, Section, TimeSlot, CourseAssignment
from data_manager import DataManager
from routine_generator import RoutineGenerator
from pdf_generator import PDFGenerator


class RoutineGeneratorGUI:
    """Main GUI class for the Routine Generator application"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Automated Class Routine Generator")
        self.root.geometry("1100x750")
        
        self.data_manager = DataManager()
        
        # Load data
        self.classrooms = self.data_manager.load_classrooms()
        self.teachers = self.data_manager.load_teachers()
        self.courses = self.data_manager.load_courses()
        self.sections = self.data_manager.load_sections()
        self.course_assignments = self.data_manager.load_course_assignments()
        self.routine = self.data_manager.load_routine()
        
        # Create GUI
        self.create_widgets()
    
    def create_widgets(self):
        """Create all GUI widgets"""
        # Create notebook (tabbed interface)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Create tabs
        self.classrooms_frame = ttk.Frame(self.notebook)
        self.teachers_frame = ttk.Frame(self.notebook)
        self.courses_frame = ttk.Frame(self.notebook)
        self.sections_frame = ttk.Frame(self.notebook)
        self.assignments_frame = ttk.Frame(self.notebook)
        self.routine_frame = ttk.Frame(self.notebook)
        self.view_frame = ttk.Frame(self.notebook)
        
        self.notebook.add(self.classrooms_frame, text="Classrooms")
        self.notebook.add(self.teachers_frame, text="Teachers")
        self.notebook.add(self.courses_frame, text="Courses")
        self.notebook.add(self.sections_frame, text="Sections")
        self.notebook.add(self.assignments_frame, text="⭐ Assign Courses")
        self.notebook.add(self.routine_frame, text="Generate Routine")
        self.notebook.add(self.view_frame, text="View Timetables")
        
        # Create content for each tab
        self.create_classrooms_tab()
        self.create_teachers_tab()
        self.create_courses_tab()
        self.create_sections_tab()
        self.create_assignments_tab()
        self.create_routine_tab()
        self.create_view_tab()
    
    # ==================== CLASSROOMS TAB ====================
    
    def create_classrooms_tab(self):
        """Create classrooms management tab"""
        frame = ttk.Frame(self.classrooms_frame, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(frame, text="Manage Classrooms", font=("Arial", 14, "bold"))
        title_label.pack(pady=10)
        
        # Input frame
        input_frame = ttk.LabelFrame(frame, text="Add/Update Classroom", padding="10")
        input_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Full Name:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        self.classroom_full_name = ttk.Entry(input_frame, width=30)
        self.classroom_full_name.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Short Code:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.classroom_short_code = ttk.Entry(input_frame, width=30)
        self.classroom_short_code.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Capacity:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
        self.classroom_capacity = ttk.Entry(input_frame, width=30)
        self.classroom_capacity.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Type:").grid(row=3, column=0, sticky=tk.W, padx=5, pady=5)
        self.classroom_type = ttk.Combobox(input_frame, width=28, values=["theory", "lab", "computer lab", "general classroom"])
        self.classroom_type.grid(row=3, column=1, padx=5, pady=5)
        
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=10)
        ttk.Button(button_frame, text="Add Classroom", command=self.add_classroom).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Update", command=self.update_classroom).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete", command=self.delete_classroom).pack(side=tk.LEFT, padx=5)
        
        # Listbox frame
        list_frame = ttk.LabelFrame(frame, text="Classrooms", padding="10")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.classroom_listbox = tk.Listbox(list_frame, height=10)
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.classroom_listbox.yview)
        self.classroom_listbox.config(yscrollcommand=scrollbar.set)
        
        self.classroom_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.classroom_listbox.bind('<<ListboxSelect>>', self.on_classroom_select)
        
        self.refresh_classroom_list()
    
    def add_classroom(self):
        """Add a new classroom"""
        try:
            classroom = Classroom(
                full_name=self.classroom_full_name.get(),
                short_code=self.classroom_short_code.get(),
                capacity=int(self.classroom_capacity.get()),
                room_type=self.classroom_type.get()
            )
            
            if self.data_manager.add_classroom(classroom, self.classrooms):
                messagebox.showinfo("Success", "Classroom added successfully!")
                self.clear_classroom_fields()
                self.refresh_classroom_list()
                self.refresh_assignment_dropdowns()
            else:
                messagebox.showerror("Error", "Classroom with this code already exists!")
        except Exception as e:
            messagebox.showerror("Error", f"Error adding classroom: {str(e)}")
    
    def update_classroom(self):
        """Update selected classroom"""
        try:
            classroom = Classroom(
                full_name=self.classroom_full_name.get(),
                short_code=self.classroom_short_code.get(),
                capacity=int(self.classroom_capacity.get()),
                room_type=self.classroom_type.get()
            )
            
            if self.data_manager.update_classroom(classroom, self.classrooms):
                messagebox.showinfo("Success", "Classroom updated successfully!")
                self.clear_classroom_fields()
                self.refresh_classroom_list()
            else:
                messagebox.showerror("Error", "Classroom not found!")
        except Exception as e:
            messagebox.showerror("Error", f"Error updating classroom: {str(e)}")
    
    def delete_classroom(self):
        """Delete selected classroom"""
        if self.classroom_listbox.curselection():
            index = self.classroom_listbox.curselection()[0]
            if self.data_manager.delete_classroom(self.classrooms[index].short_code, self.classrooms):
                messagebox.showinfo("Success", "Classroom deleted!")
                self.clear_classroom_fields()
                self.refresh_classroom_list()
    
    def on_classroom_select(self, event):
        """Handle classroom selection"""
        if self.classroom_listbox.curselection():
            index = self.classroom_listbox.curselection()[0]
            classroom = self.classrooms[index]
            self.classroom_full_name.delete(0, tk.END)
            self.classroom_full_name.insert(0, classroom.full_name)
            self.classroom_short_code.delete(0, tk.END)
            self.classroom_short_code.insert(0, classroom.short_code)
            self.classroom_capacity.delete(0, tk.END)
            self.classroom_capacity.insert(0, str(classroom.capacity))
            self.classroom_type.set(classroom.room_type)
    
    def clear_classroom_fields(self):
        """Clear classroom input fields"""
        self.classroom_full_name.delete(0, tk.END)
        self.classroom_short_code.delete(0, tk.END)
        self.classroom_capacity.delete(0, tk.END)
        self.classroom_type.set("")
    
    def refresh_classroom_list(self):
        """Refresh classroom listbox"""
        self.classroom_listbox.delete(0, tk.END)
        for classroom in self.classrooms:
            display_text = f"{classroom.full_name} ({classroom.short_code}) - Cap: {classroom.capacity} - {classroom.room_type}"
            self.classroom_listbox.insert(tk.END, display_text)
    
    # ==================== TEACHERS TAB ====================
    
    def create_teachers_tab(self):
        """Create teachers management tab"""
        frame = ttk.Frame(self.teachers_frame, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(frame, text="Manage Teachers", font=("Arial", 14, "bold"))
        title_label.pack(pady=10)
        
        # Input frame
        input_frame = ttk.LabelFrame(frame, text="Add/Update Teacher", padding="10")
        input_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Full Name:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        self.teacher_full_name = ttk.Entry(input_frame, width=30)
        self.teacher_full_name.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Short Name:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.teacher_short_name = ttk.Entry(input_frame, width=30)
        self.teacher_short_name.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Rank:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
        self.teacher_rank = ttk.Combobox(input_frame, width=28, 
                                         values=["Professor", "Associate Prof", "Assistant Prof", "Lecturer"])
        self.teacher_rank.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Seniority Level:").grid(row=3, column=0, sticky=tk.W, padx=5, pady=5)
        self.teacher_seniority = ttk.Entry(input_frame, width=30)
        self.teacher_seniority.grid(row=3, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Max Hours/Week:").grid(row=4, column=0, sticky=tk.W, padx=5, pady=5)
        self.teacher_max_hours = ttk.Entry(input_frame, width=30)
        self.teacher_max_hours.grid(row=4, column=1, padx=5, pady=5)
        
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=5, column=0, columnspan=2, pady=10)
        ttk.Button(button_frame, text="Add Teacher", command=self.add_teacher).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Update", command=self.update_teacher).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete", command=self.delete_teacher).pack(side=tk.LEFT, padx=5)
        
        # Listbox frame
        list_frame = ttk.LabelFrame(frame, text="Teachers", padding="10")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.teacher_listbox = tk.Listbox(list_frame, height=10)
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.teacher_listbox.yview)
        self.teacher_listbox.config(yscrollcommand=scrollbar.set)
        
        self.teacher_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.teacher_listbox.bind('<<ListboxSelect>>', self.on_teacher_select)
        
        self.refresh_teacher_list()
    
    def add_teacher(self):
        """Add a new teacher"""
        try:
            teacher = Teacher(
                full_name=self.teacher_full_name.get(),
                short_name=self.teacher_short_name.get(),
                rank=self.teacher_rank.get(),
                seniority_level=int(self.teacher_seniority.get()),
                max_hours_per_week=int(self.teacher_max_hours.get())
            )
            
            if self.data_manager.add_teacher(teacher, self.teachers):
                messagebox.showinfo("Success", "Teacher added successfully!")
                self.clear_teacher_fields()
                self.refresh_teacher_list()
                self.refresh_assignment_dropdowns()
            else:
                messagebox.showerror("Error", "Teacher with this short name already exists!")
        except Exception as e:
            messagebox.showerror("Error", f"Error adding teacher: {str(e)}")
    
    def update_teacher(self):
        """Update selected teacher"""
        try:
            teacher = Teacher(
                full_name=self.teacher_full_name.get(),
                short_name=self.teacher_short_name.get(),
                rank=self.teacher_rank.get(),
                seniority_level=int(self.teacher_seniority.get()),
                max_hours_per_week=int(self.teacher_max_hours.get())
            )
            
            if self.data_manager.update_teacher(teacher, self.teachers):
                messagebox.showinfo("Success", "Teacher updated successfully!")
                self.clear_teacher_fields()
                self.refresh_teacher_list()
            else:
                messagebox.showerror("Error", "Teacher not found!")
        except Exception as e:
            messagebox.showerror("Error", f"Error updating teacher: {str(e)}")
    
    def delete_teacher(self):
        """Delete selected teacher"""
        if self.teacher_listbox.curselection():
            index = self.teacher_listbox.curselection()[0]
            if self.data_manager.delete_teacher(self.teachers[index].short_name, self.teachers):
                messagebox.showinfo("Success", "Teacher deleted!")
                self.clear_teacher_fields()
                self.refresh_teacher_list()
    
    def on_teacher_select(self, event):
        """Handle teacher selection"""
        if self.teacher_listbox.curselection():
            index = self.teacher_listbox.curselection()[0]
            teacher = self.teachers[index]
            self.teacher_full_name.delete(0, tk.END)
            self.teacher_full_name.insert(0, teacher.full_name)
            self.teacher_short_name.delete(0, tk.END)
            self.teacher_short_name.insert(0, teacher.short_name)
            self.teacher_rank.set(teacher.rank)
            self.teacher_seniority.delete(0, tk.END)
            self.teacher_seniority.insert(0, str(teacher.seniority_level))
            self.teacher_max_hours.delete(0, tk.END)
            self.teacher_max_hours.insert(0, str(teacher.max_hours_per_week))
    
    def clear_teacher_fields(self):
        """Clear teacher input fields"""
        self.teacher_full_name.delete(0, tk.END)
        self.teacher_short_name.delete(0, tk.END)
        self.teacher_rank.set("")
        self.teacher_seniority.delete(0, tk.END)
        self.teacher_max_hours.delete(0, tk.END)
    
    def refresh_teacher_list(self):
        """Refresh teacher listbox"""
        self.teacher_listbox.delete(0, tk.END)
        for teacher in self.teachers:
            display_text = f"{teacher.full_name} ({teacher.short_name}) - {teacher.rank} - Level: {teacher.seniority_level}"
            self.teacher_listbox.insert(tk.END, display_text)
    
    # ==================== COURSES TAB ====================
    
    def create_courses_tab(self):
        """Create courses management tab"""
        frame = ttk.Frame(self.courses_frame, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(frame, text="Manage Courses", font=("Arial", 14, "bold"))
        title_label.pack(pady=10)
        
        # Input frame
        input_frame = ttk.LabelFrame(frame, text="Add/Update Course", padding="10")
        input_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Course Title:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        self.course_title = ttk.Entry(input_frame, width=30)
        self.course_title.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Short Code:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.course_code = ttk.Entry(input_frame, width=30)
        self.course_code.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Credit Hours:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
        self.course_credits = ttk.Entry(input_frame, width=30)
        self.course_credits.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Duration (hours):").grid(row=3, column=0, sticky=tk.W, padx=5, pady=5)
        self.course_duration = ttk.Combobox(input_frame, width=28, values=["1", "2", "3"])
        self.course_duration.grid(row=3, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Required Room Type:").grid(row=4, column=0, sticky=tk.W, padx=5, pady=5)
        self.course_room_type = ttk.Combobox(input_frame, width=28, 
                                            values=["Any", "theory", "lab", "computer lab"])
        self.course_room_type.grid(row=4, column=1, padx=5, pady=5)
        
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=5, column=0, columnspan=2, pady=10)
        ttk.Button(button_frame, text="Add Course", command=self.add_course).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Update", command=self.update_course).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete", command=self.delete_course).pack(side=tk.LEFT, padx=5)
        
        # Listbox frame
        list_frame = ttk.LabelFrame(frame, text="Courses", padding="10")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.course_listbox = tk.Listbox(list_frame, height=10)
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.course_listbox.yview)
        self.course_listbox.config(yscrollcommand=scrollbar.set)
        
        self.course_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.course_listbox.bind('<<ListboxSelect>>', self.on_course_select)
        
        self.refresh_course_list()
    
    def add_course(self):
        """Add a new course"""
        try:
            room_type = self.course_room_type.get()
            if room_type == "Any":
                room_type = None
            
            course = Course(
                title=self.course_title.get(),
                short_code=self.course_code.get(),
                credit_hours=int(self.course_credits.get()),
                required_duration=int(self.course_duration.get()),
                required_room_type=room_type
            )
            
            if self.data_manager.add_course(course, self.courses):
                messagebox.showinfo("Success", "Course added successfully!")
                self.clear_course_fields()
                self.refresh_course_list()
                self.refresh_assignment_dropdowns()
            else:
                messagebox.showerror("Error", "Course with this code already exists!")
        except Exception as e:
            messagebox.showerror("Error", f"Error adding course: {str(e)}")
    
    def update_course(self):
        """Update selected course"""
        try:
            room_type = self.course_room_type.get()
            if room_type == "Any":
                room_type = None
            
            course = Course(
                title=self.course_title.get(),
                short_code=self.course_code.get(),
                credit_hours=int(self.course_credits.get()),
                required_duration=int(self.course_duration.get()),
                required_room_type=room_type
            )
            
            if self.data_manager.update_course(course, self.courses):
                messagebox.showinfo("Success", "Course updated successfully!")
                self.clear_course_fields()
                self.refresh_course_list()
            else:
                messagebox.showerror("Error", "Course not found!")
        except Exception as e:
            messagebox.showerror("Error", f"Error updating course: {str(e)}")
    
    def delete_course(self):
        """Delete selected course"""
        if self.course_listbox.curselection():
            index = self.course_listbox.curselection()[0]
            if self.data_manager.delete_course(self.courses[index].short_code, self.courses):
                messagebox.showinfo("Success", "Course deleted!")
                self.clear_course_fields()
                self.refresh_course_list()
    
    def on_course_select(self, event):
        """Handle course selection"""
        if self.course_listbox.curselection():
            index = self.course_listbox.curselection()[0]
            course = self.courses[index]
            self.course_title.delete(0, tk.END)
            self.course_title.insert(0, course.title)
            self.course_code.delete(0, tk.END)
            self.course_code.insert(0, course.short_code)
            self.course_credits.delete(0, tk.END)
            self.course_credits.insert(0, str(course.credit_hours))
            self.course_duration.set(str(course.required_duration))
            room_type = course.required_room_type if course.required_room_type else "Any"
            self.course_room_type.set(room_type)
    
    def clear_course_fields(self):
        """Clear course input fields"""
        self.course_title.delete(0, tk.END)
        self.course_code.delete(0, tk.END)
        self.course_credits.delete(0, tk.END)
        self.course_duration.set("")
        self.course_room_type.set("")
    
    def refresh_course_list(self):
        """Refresh course listbox"""
        self.course_listbox.delete(0, tk.END)
        for course in self.courses:
            display_text = f"{course.title} ({course.short_code}) - {course.credit_hours}h - {course.required_duration}h duration"
            self.course_listbox.insert(tk.END, display_text)
    
    # ==================== SECTIONS TAB ====================
    
    def create_sections_tab(self):
        """Create sections management tab"""
        frame = ttk.Frame(self.sections_frame, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(frame, text="Manage Sections", font=("Arial", 14, "bold"))
        title_label.pack(pady=10)
        
        # Input frame
        input_frame = ttk.LabelFrame(frame, text="Add/Update Section", padding="10")
        input_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Section Name:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        self.section_name = ttk.Entry(input_frame, width=30)
        self.section_name.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Number of Students:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.section_students = ttk.Entry(input_frame, width=30)
        self.section_students.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Home Classroom:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
        classroom_codes = [c.short_code for c in self.classrooms]
        self.section_classroom = ttk.Combobox(input_frame, width=28, values=classroom_codes)
        self.section_classroom.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Number of Subsections:").grid(row=3, column=0, sticky=tk.W, padx=5, pady=5)
        self.section_subsections = ttk.Entry(input_frame, width=30)
        self.section_subsections.insert(0, "1")
        self.section_subsections.grid(row=3, column=1, padx=5, pady=5)
        
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=10)
        ttk.Button(button_frame, text="Add Section", command=self.add_section).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Update", command=self.update_section).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete", command=self.delete_section).pack(side=tk.LEFT, padx=5)
        
        # Listbox frame
        list_frame = ttk.LabelFrame(frame, text="Sections", padding="10")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.section_listbox = tk.Listbox(list_frame, height=10)
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.section_listbox.yview)
        self.section_listbox.config(yscrollcommand=scrollbar.set)
        
        self.section_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.section_listbox.bind('<<ListboxSelect>>', self.on_section_select)
        
        self.refresh_section_list()
    
    def add_section(self):
        """Add a new section"""
        try:
            section = Section(
                name=self.section_name.get(),
                num_students=int(self.section_students.get()),
                home_classroom_code=self.section_classroom.get(),
                subsections=int(self.section_subsections.get())
            )
            
            if self.data_manager.add_section(section, self.sections):
                messagebox.showinfo("Success", "Section added successfully!")
                self.clear_section_fields()
                self.refresh_section_list()
                self.refresh_assignment_dropdowns()
            else:
                messagebox.showerror("Error", "Section with this name already exists!")
        except Exception as e:
            messagebox.showerror("Error", f"Error adding section: {str(e)}")
    
    def update_section(self):
        """Update selected section"""
        try:
            section = Section(
                name=self.section_name.get(),
                num_students=int(self.section_students.get()),
                home_classroom_code=self.section_classroom.get(),
                subsections=int(self.section_subsections.get())
            )
            
            if self.data_manager.update_section(section, self.sections):
                messagebox.showinfo("Success", "Section updated successfully!")
                self.clear_section_fields()
                self.refresh_section_list()
            else:
                messagebox.showerror("Error", "Section not found!")
        except Exception as e:
            messagebox.showerror("Error", f"Error updating section: {str(e)}")
    
    def delete_section(self):
        """Delete selected section"""
        if self.section_listbox.curselection():
            index = self.section_listbox.curselection()[0]
            if self.data_manager.delete_section(self.sections[index].name, self.sections):
                messagebox.showinfo("Success", "Section deleted!")
                self.clear_section_fields()
                self.refresh_section_list()
    
    def on_section_select(self, event):
        """Handle section selection"""
        if self.section_listbox.curselection():
            index = self.section_listbox.curselection()[0]
            section = self.sections[index]
            self.section_name.delete(0, tk.END)
            self.section_name.insert(0, section.name)
            self.section_students.delete(0, tk.END)
            self.section_students.insert(0, str(section.num_students))
            self.section_classroom.set(section.home_classroom_code)
            self.section_subsections.delete(0, tk.END)
            self.section_subsections.insert(0, str(section.subsections))
    
    def clear_section_fields(self):
        """Clear section input fields"""
        self.section_name.delete(0, tk.END)
        self.section_students.delete(0, tk.END)
        self.section_classroom.set("")
        self.section_subsections.delete(0, tk.END)
        self.section_subsections.insert(0, "1")
    
    def refresh_section_list(self):
        """Refresh section listbox"""
        self.section_listbox.delete(0, tk.END)
        for section in self.sections:
            display_text = f"{section.name} - {section.num_students} students - {section.home_classroom_code}"
            self.section_listbox.insert(tk.END, display_text)
    
    def refresh_assignment_dropdowns(self):
        """Refresh dropdowns in assignment tab when data changes"""
        if hasattr(self, 'assign_section'):
            section_names = [s.name for s in self.sections]
            self.assign_section['values'] = section_names
        
        if hasattr(self, 'assign_course'):
            course_codes = [c.short_code for c in self.courses]
            self.assign_course['values'] = course_codes
        
        if hasattr(self, 'assign_teacher'):
            teacher_names = [t.short_name for t in self.teachers]
            self.assign_teacher['values'] = teacher_names
    
    # ==================== COURSE ASSIGNMENTS TAB ====================
    
    def create_assignments_tab(self):
        """Create course assignments tab - CRITICAL FOR ROUTINE GENERATION!"""
        frame = ttk.Frame(self.assignments_frame, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(frame, text="⭐ Assign Courses to Sections and Teachers", font=("Arial", 14, "bold"))
        title_label.pack(pady=10)
        
        info_label = ttk.Label(frame, text="IMPORTANT: You must assign courses before generating the routine!", foreground="red", font=("Arial", 10, "bold"))
        info_label.pack(pady=5)
        
        # Input frame
        input_frame = ttk.LabelFrame(frame, text="Create Course Assignment", padding="10")
        input_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Section:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        section_names = [s.name for s in self.sections]
        self.assign_section = ttk.Combobox(input_frame, width=28, values=section_names)
        self.assign_section.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Course:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        course_codes = [c.short_code for c in self.courses]
        self.assign_course = ttk.Combobox(input_frame, width=28, values=course_codes)
        self.assign_course.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Teacher:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
        teacher_names = [t.short_name for t in self.teachers]
        self.assign_teacher = ttk.Combobox(input_frame, width=28, values=teacher_names)
        self.assign_teacher.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Sessions/Week:").grid(row=3, column=0, sticky=tk.W, padx=5, pady=5)
        self.assign_sessions = ttk.Spinbox(input_frame, from_=1, to=5, width=28)
        self.assign_sessions.set(1)
        self.assign_sessions.grid(row=3, column=1, padx=5, pady=5)
        
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=10)
        ttk.Button(button_frame, text="Add Assignment", command=self.add_assignment).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete", command=self.delete_assignment).pack(side=tk.LEFT, padx=5)
        
        # Time Slots frame (for adding specific day/time combinations)
        slots_frame = ttk.LabelFrame(frame, text="Add Time Slots (Optional - for specific scheduling)", padding="10")
        slots_frame.pack(fill=tk.X, padx=5, pady=5)
        
        slot_input = ttk.Frame(slots_frame)
        slot_input.pack(fill=tk.X, pady=5)
        
        ttk.Label(slot_input, text="Day:").pack(side=tk.LEFT, padx=5)
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        self.slot_day = ttk.Combobox(slot_input, width=12, values=days)
        self.slot_day.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(slot_input, text="Time Slot:").pack(side=tk.LEFT, padx=5)
        slot_names = ["1st (8:00-8:50)", "2nd (9:00-9:50)", "3rd (10:00-10:50)", 
                     "4th (11:00-11:50)", "5th (12:00-12:50)", "6th (1:00-1:30 Break)",
                     "7th (2:00-2:50)", "8th (3:00-3:50)", "9th (4:00-4:50)"]
        self.slot_time = ttk.Combobox(slot_input, width=18, values=slot_names)
        self.slot_time.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(slot_input, text="Slots:").pack(side=tk.LEFT, padx=5)
        self.slot_duration = ttk.Spinbox(slot_input, from_=1, to=3, width=5)
        self.slot_duration.set(1)
        self.slot_duration.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(slot_input, text="Add Slot", command=self.add_time_slot).pack(side=tk.LEFT, padx=5)
        
        # Selected assignment for adding slots
        ttk.Label(slots_frame, text="Selected Assignment:").pack(anchor=tk.W, padx=5)
        self.selected_assignment_label = ttk.Label(slots_frame, text="None", foreground="blue")
        self.selected_assignment_label.pack(anchor=tk.W, padx=5)
        
        # Slots list for selected assignment
        ttk.Label(slots_frame, text="Time Slots:").pack(anchor=tk.W, padx=5, pady=(5,0))
        self.slots_listbox = tk.Listbox(slots_frame, height=4)
        self.slots_listbox.pack(fill=tk.X, padx=5, pady=5)
        ttk.Button(slots_frame, text="Remove Slot", command=self.remove_time_slot).pack(pady=5)
        
        # Listbox frame
        list_frame = ttk.LabelFrame(frame, text="Course Assignments", padding="10")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.assignments_listbox = tk.Listbox(list_frame, height=15)
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.assignments_listbox.yview)
        self.assignments_listbox.config(yscrollcommand=scrollbar.set)
        
        self.assignments_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.assignments_listbox.bind('<<ListboxSelect>>', self.on_assignment_select)
        
        self.refresh_assignments_list()
    
    def add_assignment(self):
        """Add a course assignment"""
        try:
            assignment = CourseAssignment(
                course_code=self.assign_course.get(),
                section_name=self.assign_section.get(),
                teacher_short_name=self.assign_teacher.get(),
                sessions_per_week=int(self.assign_sessions.get()),
                scheduled_slots=[]
            )
            
            if self.data_manager.add_course_assignment(assignment, self.course_assignments):
                messagebox.showinfo("Success", "Course assignment added! Now you can add time slots below.")
                self.clear_assignment_fields()
                self.refresh_assignments_list()
            else:
                messagebox.showerror("Error", "This assignment already exists!")
        except Exception as e:
            messagebox.showerror("Error", f"Error adding assignment: {str(e)}")
    
    def add_time_slot(self):
        """Add a time slot to the selected assignment"""
        if not self.assignments_listbox.curselection():
            messagebox.showerror("Error", "Please select an assignment first!")
            return
        
        day = self.slot_day.get()
        slot_str = self.slot_time.get()
        
        if not day or not slot_str:
            messagebox.showerror("Error", "Please select both day and time slot!")
            return
        
        try:
            # Extract slot name (1st, 2nd, etc.)
            slot_name = slot_str.split()[0]
            num_slots = int(self.slot_duration.get())
            
            # Get selected assignment
            index = self.assignments_listbox.curselection()[0]
            assignment = self.course_assignments[index]
            
            # Create time slots based on duration
            slot_names = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th", "9th"]
            start_idx = slot_names.index(slot_name)
            
            # For multi-slot classes, combine time slots
            if num_slots == 1:
                time_slot = TimeSlot.from_slot_name(slot_name)
            else:
                # Combine multiple consecutive slots
                start_time = TimeSlot.STANDARD_SLOTS[slot_names[start_idx]][0]
                end_time = TimeSlot.STANDARD_SLOTS[slot_names[start_idx + num_slots - 1]][1]
                time_slot = TimeSlot(start_time, end_time)
            
            # Add to assignment
            assignment.scheduled_slots.append((day, time_slot))
            
            # Save
            self.data_manager.save_course_assignments(self.course_assignments)
            
            # Refresh display
            self.refresh_slots_display(assignment)
            self.refresh_assignments_list()
            
            messagebox.showinfo("Success", f"Added {day} {slot_name} to assignment!")
        except Exception as e:
            messagebox.showerror("Error", f"Error adding slot: {str(e)}")
    
    def remove_time_slot(self):
        """Remove a time slot from the selected assignment"""
        if not self.assignments_listbox.curselection():
            return
        
        if not self.slots_listbox.curselection():
            messagebox.showerror("Error", "Please select a slot to remove!")
            return
        
        try:
            assign_idx = self.assignments_listbox.curselection()[0]
            slot_idx = self.slots_listbox.curselection()[0]
            
            assignment = self.course_assignments[assign_idx]
            del assignment.scheduled_slots[slot_idx]
            
            self.data_manager.save_course_assignments(self.course_assignments)
            self.refresh_slots_display(assignment)
            self.refresh_assignments_list()
            
            messagebox.showinfo("Success", "Slot removed!")
        except Exception as e:
            messagebox.showerror("Error", f"Error removing slot: {str(e)}")
    
    def refresh_slots_display(self, assignment):
        """Refresh the slots listbox for an assignment"""
        self.slots_listbox.delete(0, tk.END)
        for day, time_slot in assignment.scheduled_slots:
            slot_name = time_slot.get_slot_name()
            display = f"{day}: {slot_name} ({time_slot.start_time}-{time_slot.end_time})"
            self.slots_listbox.insert(tk.END, display)
    
    def delete_assignment(self):
        """Delete selected assignment"""
        if self.assignments_listbox.curselection():
            index = self.assignments_listbox.curselection()[0]
            if self.data_manager.delete_course_assignment(self.course_assignments[index], self.course_assignments):
                messagebox.showinfo("Success", "Assignment deleted!")
                self.refresh_assignments_list()
    
    def on_assignment_select(self, event):
        """Handle assignment selection"""
        if self.assignments_listbox.curselection():
            index = self.assignments_listbox.curselection()[0]
            assignment = self.course_assignments[index]
            self.assign_section.set(assignment.section_name)
            self.assign_course.set(assignment.course_code)
            self.assign_teacher.set(assignment.teacher_short_name)
            self.assign_sessions.delete(0, tk.END)
            self.assign_sessions.insert(0, str(assignment.sessions_per_week))
            
            # Update label and slots display
            display_text = f"{assignment.section_name} → {assignment.course_code} (Teacher: {assignment.teacher_short_name})"
            self.selected_assignment_label.config(text=display_text)
            self.refresh_slots_display(assignment)
    
    def clear_assignment_fields(self):
        """Clear assignment input fields"""
        self.assign_section.set("")
        self.assign_course.set("")
        self.assign_teacher.set("")
        self.assign_sessions.delete(0, tk.END)
        self.assign_sessions.set(1)
        self.selected_assignment_label.config(text="None")
        self.slots_listbox.delete(0, tk.END)
    
    def refresh_assignments_list(self):
        """Refresh assignments listbox"""
        self.assignments_listbox.delete(0, tk.END)
        for assignment in self.course_assignments:
            # Get full names for display
            section = next((s for s in self.sections if s.name == assignment.section_name), None)
            course = next((c for c in self.courses if c.short_code == assignment.course_code), None)
            teacher = next((t for t in self.teachers if t.short_name == assignment.teacher_short_name), None)
            
            section_name = section.name if section else assignment.section_name
            course_name = course.short_code if course else assignment.course_code
            teacher_name = teacher.short_name if teacher else assignment.teacher_short_name
            
            # Build display text with scheduled slots
            display_text = f"{section_name} → {course_name} (Teacher: {teacher_name}"
            
            if assignment.scheduled_slots:
                display_text += f", {len(assignment.scheduled_slots)} slots"
            else:
                display_text += f", {assignment.sessions_per_week} sessions/week"
            
            display_text += ")"
            self.assignments_listbox.insert(tk.END, display_text)
    
    # ==================== ROUTINE GENERATION TAB ====================
    
    def create_routine_tab(self):
        """Create routine generation tab"""
        frame = ttk.Frame(self.routine_frame, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(frame, text="Generate Routine", font=("Arial", 14, "bold"))
        title_label.pack(pady=10)
        
        # Info frame
        info_frame = ttk.LabelFrame(frame, text="Routine Status", padding="10")
        info_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.routine_info = tk.Text(info_frame, height=5, width=80, state=tk.DISABLED)
        self.routine_info.pack(fill=tk.BOTH, expand=True)
        
        # Button frame
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, padx=5, pady=10)
        
        ttk.Button(button_frame, text="Generate Routine", command=self.generate_routine).pack(side=tk.LEFT, padx=5)
        
        # Export PDF frame
        export_frame = ttk.LabelFrame(frame, text="Export to PDF", padding="10")
        export_frame.pack(fill=tk.X, padx=5, pady=5)
        
        export_controls = ttk.Frame(export_frame)
        export_controls.pack(fill=tk.X, pady=5)
        
        ttk.Label(export_controls, text="Export Type:").pack(side=tk.LEFT, padx=5)
        self.export_type = ttk.Combobox(export_controls, width=15, 
                                       values=["All Routines", "Section", "Teacher", "Classroom"],
                                       state="readonly")
        self.export_type.pack(side=tk.LEFT, padx=5)
        self.export_type.current(0)
        self.export_type.bind("<<ComboboxSelected>>", self.on_export_type_change)
        
        # Selection frame for individual exports
        select_export_frame = ttk.Frame(export_controls)
        select_export_frame.pack(side=tk.LEFT, padx=10)
        
        ttk.Label(select_export_frame, text="Select:").pack(side=tk.LEFT, padx=5)
        self.export_item_combo = ttk.Combobox(select_export_frame, width=30, state="disabled")
        self.export_item_combo.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(export_controls, text="Export PDF", command=self.export_routine_pdf).pack(side=tk.LEFT, padx=5)
        
        # Conflicts frame
        conflicts_frame = ttk.LabelFrame(frame, text="Conflicts Detected", padding="10")
        conflicts_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.conflicts_listbox = tk.Listbox(conflicts_frame, height=10)
        scrollbar = ttk.Scrollbar(conflicts_frame, orient=tk.VERTICAL, command=self.conflicts_listbox.yview)
        self.conflicts_listbox.config(yscrollcommand=scrollbar.set)
        
        self.conflicts_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.update_routine_info()
    
    def generate_routine(self):
        """Generate the routine"""
        # Reload assignments to get any new ones added
        self.course_assignments = self.data_manager.load_course_assignments()
        
        if not self.classrooms or not self.teachers or not self.courses or not self.sections:
            messagebox.showerror("Error", "Please add classrooms, teachers, courses, and sections first!")
            return
        
        if not self.course_assignments:
            messagebox.showerror("Error", "Please assign courses to sections and teachers first! (Use '⭐ Assign Courses' tab)")
            return
        
        try:
            generator = RoutineGenerator(self.classrooms, self.teachers, self.courses, self.sections, 
                                        course_assignments=self.course_assignments)
            self.routine = generator.generate()
            self.data_manager.save_routine(self.routine)
            
            messagebox.showinfo("Success", "Routine generated successfully!")
            self.update_routine_info()
        except Exception as e:
            messagebox.showerror("Error", f"Error generating routine: {str(e)}")
    
    def on_export_type_change(self, event=None):
        """Update export item combo when export type changes"""
        export_type = self.export_type.get()
        
        if export_type == "All Routines":
            self.export_item_combo.config(state="disabled")
            self.export_item_combo.set("")
        else:
            self.export_item_combo.config(state="readonly")
            self.update_export_item_combo()
    
    def update_export_item_combo(self):
        """Update the export item combo based on selected export type"""
        export_type = self.export_type.get()
        
        if export_type == "Section":
            items = [s.name for s in self.sections]
        elif export_type == "Teacher":
            items = [f"{t.full_name} ({t.short_name})" for t in self.teachers]
        elif export_type == "Classroom":
            items = [f"{c.full_name} ({c.short_code})" for c in self.classrooms]
        else:
            items = []
        
        self.export_item_combo['values'] = items
        if items:
            self.export_item_combo.current(0)
    
    def export_routine_pdf(self):
        """Export routine to PDF based on selected type"""
        if not self.routine.entries:
            messagebox.showerror("Error", "Generate routine first!")
            return
        
        export_type = self.export_type.get()
        
        try:
            file_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF files", "*.pdf")])
            if not file_path:
                return
            
            pdf_gen = PDFGenerator(self.routine, self.courses, self.teachers, self.classrooms, self.sections)
            
            if export_type == "All Routines":
                # Export all routines together
                pdf_gen.generate_pdf(file_path)
                messagebox.showinfo("Success", f"All routines exported to {file_path}")
            
            elif export_type == "Section":
                selected_item = self.export_item_combo.get()
                if not selected_item:
                    messagebox.showerror("Error", "Please select a section!")
                    return
                pdf_gen.generate_section_pdf(file_path, selected_item)
                messagebox.showinfo("Success", f"Section timetable exported to {file_path}")
            
            elif export_type == "Teacher":
                selected_item = self.export_item_combo.get()
                if not selected_item:
                    messagebox.showerror("Error", "Please select a teacher!")
                    return
                # Extract short name from "Full Name (Short)"
                short_name = selected_item.split('(')[-1].strip(')')
                pdf_gen.generate_teacher_pdf(file_path, short_name, selected_item)
                messagebox.showinfo("Success", f"Teacher timetable exported to {file_path}")
            
            elif export_type == "Classroom":
                selected_item = self.export_item_combo.get()
                if not selected_item:
                    messagebox.showerror("Error", "Please select a classroom!")
                    return
                # Extract short code from "Full Name (Code)"
                short_code = selected_item.split('(')[-1].strip(')')
                pdf_gen.generate_classroom_pdf(file_path, short_code, selected_item)
                messagebox.showinfo("Success", f"Classroom timetable exported to {file_path}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error exporting PDF: {str(e)}")
    
    def clear_routine(self):
        """Clear the routine"""
        self.routine = Routine()
        self.data_manager.save_routine(self.routine)
        messagebox.showinfo("Success", "Routine cleared!")
        self.update_routine_info()
    
    def update_routine_info(self):
        """Update routine information display"""
        self.routine_info.config(state=tk.NORMAL)
        self.routine_info.delete(1.0, tk.END)
        
        info_text = f"Total Entries: {len(self.routine.entries)}\n"
        info_text += f"Conflicts: {len(self.routine.conflicts)}\n\n"
        
        if self.routine.entries:
            info_text += f"First Entry: {self.routine.entries[0].day} - {self.routine.entries[0].time_slot.start_time}\n"
            info_text += f"Last Entry: {self.routine.entries[-1].day} - {self.routine.entries[-1].time_slot.end_time}\n"
        else:
            info_text += "No routine generated yet.\n"
        
        self.routine_info.insert(1.0, info_text)
        self.routine_info.config(state=tk.DISABLED)
        
        # Update conflicts listbox
        self.conflicts_listbox.delete(0, tk.END)
        for conflict in self.routine.conflicts:
            self.conflicts_listbox.insert(tk.END, conflict)
    
    # ==================== VIEW TIMETABLES TAB ====================
    
    def create_view_tab(self):
        """Create view timetables tab with visual grid"""
        frame = ttk.Frame(self.view_frame, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(frame, text="View Timetables - Visual Grid", font=("Arial", 14, "bold"))
        title_label.pack(pady=10)
        
        # Filter type selection
        filter_frame = ttk.LabelFrame(frame, text="Select Timetable Type", padding="10")
        filter_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(filter_frame, text="View By:").pack(side=tk.LEFT, padx=5)
        self.view_filter_type = ttk.Combobox(filter_frame, width=15, 
                                            values=["Section", "Teacher", "Classroom", "Course"],
                                            state="readonly")
        self.view_filter_type.pack(side=tk.LEFT, padx=5)
        self.view_filter_type.current(0)
        self.view_filter_type.bind("<<ComboboxSelected>>", self.on_view_filter_change)
        
        # Selection frame
        select_frame = ttk.Frame(filter_frame)
        select_frame.pack(side=tk.LEFT, padx=10)
        
        ttk.Label(select_frame, text="Select:").pack(side=tk.LEFT, padx=5)
        self.grid_item_combo = ttk.Combobox(select_frame, width=30)
        self.grid_item_combo.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(select_frame, text="Show Grid", command=self.show_visual_grid).pack(side=tk.LEFT, padx=5)
        
        # Initialize with sections
        self.update_grid_item_combo()
        
        # Grid container with scrollbar
        grid_container = ttk.Frame(frame)
        grid_container.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Create canvas with scrollbar
        canvas = tk.Canvas(grid_container, bg="white")
        scrollbar_y = ttk.Scrollbar(grid_container, orient=tk.VERTICAL, command=canvas.yview)
        scrollbar_x = ttk.Scrollbar(grid_container, orient=tk.HORIZONTAL, command=canvas.xview)
        
        self.grid_frame = ttk.Frame(canvas)
        self.grid_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        
        canvas.create_window((0, 0), window=self.grid_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)
        
        canvas.grid(row=0, column=0, sticky="nsew")
        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")
        
        grid_container.grid_rowconfigure(0, weight=1)
        grid_container.grid_columnconfigure(0, weight=1)
        
        self.grid_canvas = canvas
    
    def on_view_filter_change(self, event=None):
        """Update item combo when filter type changes"""
        self.update_grid_item_combo()
    
    def update_grid_item_combo(self):
        """Update the item combo based on selected filter type"""
        filter_type = self.view_filter_type.get()
        
        if filter_type == "Section":
            items = [s.name for s in self.sections]
        elif filter_type == "Teacher":
            items = [f"{t.full_name} ({t.short_name})" for t in self.teachers]
        elif filter_type == "Classroom":
            items = [f"{c.full_name} ({c.short_code})" for c in self.classrooms]
        elif filter_type == "Course":
            items = [f"{c.title} ({c.short_code})" for c in self.courses]
        else:
            items = []
        
        self.grid_item_combo['values'] = items
        if items:
            self.grid_item_combo.current(0)
    
    def show_visual_grid(self):
        """Display visual timetable grid like the image"""
        # Clear existing grid
        for widget in self.grid_frame.winfo_children():
            widget.destroy()
        
        if not self.routine.entries:
            messagebox.showerror("Error", "Generate routine first!")
            return
        
        filter_type = self.view_filter_type.get()
        selected_item = self.grid_item_combo.get()
        
        if not selected_item:
            messagebox.showerror("Error", f"Select a {filter_type.lower()}!")
            return
        
        # Filter entries based on type
        if filter_type == "Section":
            filtered_entries = [e for e in self.routine.entries if e.section_name == selected_item]
            title_text = f"Section: {selected_item}"
        elif filter_type == "Teacher":
            # Extract short name from "Full Name (Short)"
            short_name = selected_item.split('(')[-1].strip(')')
            filtered_entries = [e for e in self.routine.entries if e.teacher_short_name == short_name]
            title_text = f"Teacher: {selected_item}"
        elif filter_type == "Classroom":
            # Extract short code from "Full Name (Code)"
            short_code = selected_item.split('(')[-1].strip(')')
            filtered_entries = [e for e in self.routine.entries if e.classroom_code == short_code]
            title_text = f"Classroom: {selected_item}"
        elif filter_type == "Course":
            # Extract short code from "Title (Code)"
            short_code = selected_item.split('(')[-1].strip(')')
            filtered_entries = [e for e in self.routine.entries if e.course_code == short_code]
            title_text = f"Course: {selected_item}"
        else:
            filtered_entries = []
            title_text = "Timetable"
        
        # Create grid header
        days = ["Sa", "Su", "Mo", "Tu", "We", "Th", "Fr"]
        day_full = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        slots = ["1st\n8:00-8:50", "2nd\n9:00-9:50", "3rd\n10:00-10:50", 
                "4th\n11:00-11:50", "5th\n12:00-12:50", "6th\n1:00-1:30\nBreak",
                "7th\n2:00-2:50", "8th\n3:00-3:50", "9th\n4:00-4:50"]
        
        # Title
        title = tk.Label(self.grid_frame, text=f"Timetable - {title_text}", 
                        font=("Arial", 16, "bold"), bg="white", pady=10)
        title.grid(row=0, column=0, columnspan=len(slots)+1, sticky="ew")
        
        # Header row - time slots
        tk.Label(self.grid_frame, text="", relief="ridge", borderwidth=2, 
                width=8, height=3, bg="lightgray").grid(row=1, column=0, sticky="nsew")
        
        for col, slot in enumerate(slots, 1):
            tk.Label(self.grid_frame, text=slot, relief="ridge", borderwidth=2, 
                    width=12, height=3, bg="lightblue", font=("Arial", 9, "bold")).grid(
                    row=1, column=col, sticky="nsew")
        
        # Create grid for each day
        for row, (day_short, day_long) in enumerate(zip(days, day_full), 2):
            # Day label
            tk.Label(self.grid_frame, text=day_short, relief="ridge", borderwidth=2,
                    width=8, height=4, bg="lightyellow", font=("Arial", 12, "bold")).grid(
                    row=row, column=0, sticky="nsew")
            
            # Time slots for this day
            for col, slot_num in enumerate(["1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th", "9th"], 1):
                # Find entries for this day and slot
                cell_entries = []
                for entry in filtered_entries:
                    if day_long.startswith(entry.day[:3]):  # Match first 3 letters
                        slot_name = entry.time_slot.get_slot_name()
                        if slot_name == slot_num or slot_name.startswith(slot_num):
                            cell_entries.append(entry)
                
                # Create cell content based on filter type
                if cell_entries:
                    cell_text = ""
                    for entry in cell_entries:
                        # Show different info based on what's being filtered
                        if filter_type == "Section":
                            cell_text += f"{entry.course_code}\n{entry.classroom_code}\n({entry.teacher_short_name})\n"
                        elif filter_type == "Teacher":
                            cell_text += f"{entry.course_code}\n{entry.section_name}\n{entry.classroom_code}\n"
                        elif filter_type == "Classroom":
                            cell_text += f"{entry.course_code}\n{entry.section_name}\n({entry.teacher_short_name})\n"
                        elif filter_type == "Course":
                            cell_text += f"{entry.section_name}\n{entry.classroom_code}\n({entry.teacher_short_name})\n"
                    
                    cell = tk.Label(self.grid_frame, text=cell_text.strip(), 
                                  relief="ridge", borderwidth=2, width=12, height=4,
                                  bg="lightgreen", font=("Arial", 8), justify="center",
                                  wraplength=90)
                else:
                    cell = tk.Label(self.grid_frame, text="", relief="ridge", 
                                  borderwidth=2, width=12, height=4, bg="white")
                
                cell.grid(row=row, column=col, sticky="nsew")
    


def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = RoutineGeneratorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
