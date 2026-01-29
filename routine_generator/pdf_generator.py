"""
PDF Generator for exporting routines using ReportLab
Creates professional timetables in PDF format
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from typing import List
from models import Routine, Course, Teacher, Classroom, Section, RoutineEntry


class PDFGenerator:
    """Generates PDF documents from routine data"""
    
    def __init__(self, routine: Routine, courses: List[Course], 
                 teachers: List[Teacher], classrooms: List[Classroom], 
                 sections: List[Section]):
        self.routine = routine
        self.courses = courses
        self.teachers = teachers
        self.classrooms = classrooms
        self.sections = sections
    
    def generate_pdf(self, file_path: str):
        """Generate complete PDF with all timetables"""
        doc = SimpleDocTemplate(file_path, pagesize=A4, 
                               rightMargin=0.5*inch, leftMargin=0.5*inch,
                               topMargin=0.5*inch, bottomMargin=0.5*inch)
        
        story = []
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            textColor=colors.HexColor('#003366'),
            alignment=1,
            spaceAfter=10
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=12,
            textColor=colors.HexColor('#003366'),
            spaceAfter=6
        )
        
        # Title
        story.append(Paragraph("AUTOMATED CLASS ROUTINE", title_style))
        story.append(Spacer(1, 0.2*inch))
        
        # Summary
        summary_data = [
            ["Total Classes", str(len(self.routine.entries))],
            ["Total Conflicts", str(len(self.routine.conflicts))]
        ]
        summary_table = Table(summary_data, colWidths=[2*inch, 2*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#E8F0F5')),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        story.append(summary_table)
        story.append(Spacer(1, 0.3*inch))
        
        # Section Timetables (Grid Format)
        story.append(Paragraph("SECTION TIMETABLES", title_style))
        story.append(Spacer(1, 0.2*inch))
        for section in self.sections:
            grid_table = self._generate_grid_timetable("Section", section.name, heading_style)
            if grid_table:
                story.extend(grid_table)
                story.append(PageBreak())
        
        # Teacher Timetables (Grid Format)
        story.append(Paragraph("TEACHER TIMETABLES", title_style))
        story.append(Spacer(1, 0.2*inch))
        for teacher in self.teachers:
            grid_table = self._generate_grid_timetable("Teacher", teacher.short_name, heading_style,
                                                       display_name=f"{teacher.full_name} ({teacher.short_name})")
            if grid_table:
                story.extend(grid_table)
                story.append(PageBreak())
        
        # Classroom Timetables (Grid Format)
        story.append(Paragraph("CLASSROOM TIMETABLES", title_style))
        story.append(Spacer(1, 0.2*inch))
        for classroom in self.classrooms:
            grid_table = self._generate_grid_timetable("Classroom", classroom.short_code, heading_style,
                                                       display_name=f"{classroom.full_name} ({classroom.short_code})")
            if grid_table:
                story.extend(grid_table)
                story.append(PageBreak())
        
        # Course Timetables (Grid Format)
        story.append(Paragraph("COURSE TIMETABLES", title_style))
        story.append(Spacer(1, 0.2*inch))
        for course in self.courses:
            grid_table = self._generate_grid_timetable("Course", course.short_code, heading_style,
                                                       display_name=f"{course.title} ({course.short_code})")
            if grid_table:
                story.extend(grid_table)
                story.append(PageBreak())
        
        # Conflicts
        if self.routine.conflicts:
            story.append(Paragraph("DETECTED CONFLICTS", ParagraphStyle(
                'ConflictHeading',
                parent=styles['Heading2'],
                fontSize=12,
                textColor=colors.red,
                spaceAfter=6
            )))
            
            for conflict in self.routine.conflicts:
                story.append(Paragraph(f"• {conflict}", styles['Normal']))
            
            story.append(Spacer(1, 0.3*inch))
        
        # Build PDF
        doc.build(story)
    
    def _generate_section_timetable(self, section: Section, heading_style) -> list:
        """Generate timetable for a section"""
        story = []
        story.append(Paragraph(f"SECTION: {section.name}", heading_style))
        story.append(Spacer(1, 0.1*inch))
        
        entries = [e for e in self.routine.entries if e.section_name == section.name]
        
        if not entries:
            story.append(Paragraph("No classes assigned.", ParagraphStyle('Normal', fontSize=10)))
            return story
        
        # Group by day
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        for day in days:
            day_entries = [e for e in entries if e.day == day]
            if day_entries:
                story.append(self._create_day_table(day, day_entries))
                story.append(Spacer(1, 0.15*inch))
        
        return story
    
    def _generate_teacher_timetable(self, teacher: Teacher, heading_style) -> list:
        """Generate timetable for a teacher"""
        story = []
        story.append(Paragraph(f"TEACHER: {teacher.full_name} ({teacher.short_name})", heading_style))
        story.append(Spacer(1, 0.1*inch))
        
        entries = [e for e in self.routine.entries if e.teacher_short_name == teacher.short_name]
        
        if not entries:
            story.append(Paragraph("No classes assigned.", ParagraphStyle('Normal', fontSize=10)))
            return story
        
        # Group by day
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        total_hours = sum(e.time_slot.duration_hours() for e in entries)
        story.append(Paragraph(f"Total Hours: {total_hours}", ParagraphStyle('Normal', fontSize=9)))
        story.append(Spacer(1, 0.05*inch))
        
        for day in days:
            day_entries = [e for e in entries if e.day == day]
            if day_entries:
                story.append(self._create_day_table(day, day_entries))
                story.append(Spacer(1, 0.15*inch))
        
        return story
    
    def _generate_classroom_timetable(self, classroom: Classroom, heading_style) -> list:
        """Generate timetable for a classroom"""
        story = []
        story.append(Paragraph(f"CLASSROOM: {classroom.full_name} ({classroom.short_code})", heading_style))
        story.append(Spacer(1, 0.1*inch))
        
        entries = [e for e in self.routine.entries if e.classroom_code == classroom.short_code]
        
        if not entries:
            story.append(Paragraph("No classes assigned.", ParagraphStyle('Normal', fontSize=10)))
            return story
        
        # Group by day
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        for day in days:
            day_entries = [e for e in entries if e.day == day]
            if day_entries:
                story.append(self._create_day_table(day, day_entries))
                story.append(Spacer(1, 0.15*inch))
        
        return story
    
    def _generate_course_timetable(self, course: Course, heading_style) -> list:
        """Generate timetable for a course"""
        story = []
        story.append(Paragraph(f"COURSE: {course.title} ({course.short_code})", heading_style))
        story.append(Spacer(1, 0.1*inch))
        
        entries = [e for e in self.routine.entries if e.course_code == course.short_code]
        
        if not entries:
            story.append(Paragraph("No sections assigned.", ParagraphStyle('Normal', fontSize=10)))
            return story
        
        # Group by day
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        for day in days:
            day_entries = [e for e in entries if e.day == day]
            if day_entries:
                story.append(self._create_day_table(day, day_entries))
                story.append(Spacer(1, 0.15*inch))
        
        return story
    
    def _create_day_table(self, day: str, entries: List[RoutineEntry]) -> Table:
        """Create a table for a specific day"""
        # Sort by time
        entries.sort(key=lambda e: e.time_slot.start_time)
        
        # Header
        table_data = [[f"{day}", "Time", "Section", "Course", "Teacher", "Classroom"]]
        
        # Add entries
        for i, entry in enumerate(entries):
            time_str = f"{entry.time_slot.start_time} - {entry.time_slot.end_time}"
            row = [
                "" if i > 0 else day,
                time_str,
                entry.section_name,
                entry.course_code,
                entry.teacher_short_name,
                entry.classroom_code
            ]
            table_data.append(row)
        
        # Create table
        table = Table(table_data, colWidths=[0.8*inch, 1*inch, 1*inch, 0.8*inch, 0.8*inch, 0.8*inch])
        
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 9),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F0F0F0')])
        ]))
        
        return table    
    def _generate_grid_timetable(self, filter_type: str, filter_value: str, heading_style, display_name: str = None) -> list:
        """Generate grid-based timetable for any filter type"""
        story = []
        
        # Filter entries based on type
        if filter_type == "Section":
            filtered_entries = [e for e in self.routine.entries if e.section_name == filter_value]
            title = f"{filter_type.upper()}: {display_name or filter_value}"
        elif filter_type == "Teacher":
            filtered_entries = [e for e in self.routine.entries if e.teacher_short_name == filter_value]
            title = f"{filter_type.upper()}: {display_name or filter_value}"
        elif filter_type == "Classroom":
            filtered_entries = [e for e in self.routine.entries if e.classroom_code == filter_value]
            title = f"{filter_type.upper()}: {display_name or filter_value}"
        elif filter_type == "Course":
            filtered_entries = [e for e in self.routine.entries if e.course_code == filter_value]
            title = f"{filter_type.upper()}: {display_name or filter_value}"
        else:
            return story
        
        if not filtered_entries:
            return story
        
        story.append(Paragraph(title, heading_style))
        story.append(Spacer(1, 0.1*inch))
        
        # Create grid data
        days = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        day_abbr = ["Sa", "Su", "Mo", "Tu", "We", "Th", "Fr"]
        slots = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th", "9th"]
        slot_times = ["8:00-8:50", "9:00-9:50", "10:00-10:50", "11:00-11:50", 
                     "12:00-12:50", "1:00-1:30", "2:00-2:50", "3:00-3:50", "4:00-4:50"]
        
        # Build grid table data
        grid_data = []
        
        # Header row with time slots
        header_row = ["Day/Time"]
        for slot, time in zip(slots, slot_times):
            header_row.append(f"{slot}\n{time}")
        grid_data.append(header_row)
        
        # Create rows for each day
        for day, abbr in zip(days, day_abbr):
            row = [abbr]
            
            for slot_num in slots:
                # Find entries for this day and slot
                cell_entries = []
                for entry in filtered_entries:
                    if day.startswith(entry.day[:3]):
                        slot_name = entry.time_slot.get_slot_name()
                        if slot_name == slot_num or slot_name.startswith(slot_num):
                            cell_entries.append(entry)
                
                # Build cell content based on filter type
                if cell_entries:
                    cell_text = ""
                    for entry in cell_entries:
                        if filter_type == "Section":
                            cell_text += f"{entry.course_code}\n{entry.classroom_code}\n({entry.teacher_short_name})\n"
                        elif filter_type == "Teacher":
                            cell_text += f"{entry.course_code}\n{entry.section_name}\n{entry.classroom_code}\n"
                        elif filter_type == "Classroom":
                            cell_text += f"{entry.course_code}\n{entry.section_name}\n({entry.teacher_short_name})\n"
                        elif filter_type == "Course":
                            cell_text += f"{entry.section_name}\n{entry.classroom_code}\n({entry.teacher_short_name})\n"
                    row.append(cell_text.strip())
                else:
                    row.append("")
            
            grid_data.append(row)
        
        # Create table with appropriate widths
        col_widths = [0.6*inch] + [0.7*inch] * 9
        grid_table = Table(grid_data, colWidths=col_widths, rowHeights=[0.35*inch] + [0.5*inch] * 7)
        
        # Style the grid table
        grid_table.setStyle(TableStyle([
            # Header row styling
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 7),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            
            # Day column styling
            ('BACKGROUND', (0, 1), (0, -1), colors.HexColor('#FFE6B3')),
            ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 1), (0, -1), 9),
            
            # Cell styling
            ('BACKGROUND', (1, 1), (-1, -1), colors.white),
            ('FONTSIZE', (1, 1), (-1, -1), 6),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('LEFTPADDING', (0, 0), (-1, -1), 3),
            ('RIGHTPADDING', (0, 0), (-1, -1), 3),
            ('TOPPADDING', (0, 0), (-1, -1), 3),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ]))
        
        # Add green background to cells with content
        for row_idx in range(1, len(grid_data)):
            for col_idx in range(1, len(grid_data[row_idx])):
                if grid_data[row_idx][col_idx]:
                    grid_table.setStyle(TableStyle([
                        ('BACKGROUND', (col_idx, row_idx), (col_idx, row_idx), colors.HexColor('#90EE90'))
                    ]))
        
        story.append(grid_table)
        story.append(Spacer(1, 0.2*inch))
        
        return story
    def generate_section_pdf(self, file_path: str, section_name: str):
        """Generate PDF for a single section's timetable"""
        doc = SimpleDocTemplate(file_path, pagesize=A4, 
                               rightMargin=0.5*inch, leftMargin=0.5*inch,
                               topMargin=0.5*inch, bottomMargin=0.5*inch)
        
        story = []
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            textColor=colors.HexColor('#003366'),
            alignment=1,
            spaceAfter=10
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=12,
            textColor=colors.HexColor('#003366'),
            spaceAfter=6
        )
        
        story.append(Paragraph(f"TIMETABLE - SECTION: {section_name}", title_style))
        story.append(Spacer(1, 0.2*inch))
        
        # Generate grid timetable
        grid_table = self._generate_grid_timetable("Section", section_name, heading_style)
        if grid_table:
            story.extend(grid_table)
        else:
            story.append(Paragraph("No classes scheduled for this section.", styles['Normal']))
        
        doc.build(story)

    def generate_section_pdf(self, file_path: str, section_name: str):
        """Generate PDF for a single section's timetable"""
        doc = SimpleDocTemplate(file_path, pagesize=A4, 
                               rightMargin=0.5*inch, leftMargin=0.5*inch,
                               topMargin=0.5*inch, bottomMargin=0.5*inch)
        
        story = []
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            textColor=colors.HexColor('#003366'),
            alignment=1,
            spaceAfter=10
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=12,
            textColor=colors.HexColor('#003366'),
            spaceAfter=6
        )
        
        story.append(Paragraph(f"TIMETABLE - SECTION: {section_name}", title_style))
        story.append(Spacer(1, 0.2*inch))
        
        # Generate grid timetable
        grid_table = self._generate_grid_timetable("Section", section_name, heading_style)
        if grid_table:
            story.extend(grid_table)
        else:
            story.append(Paragraph("No classes scheduled for this section.", styles['Normal']))
        
        doc.build(story)
    
    def generate_teacher_pdf(self, file_path: str, teacher_short_name: str, display_name: str):
        """Generate PDF for a single teacher's timetable"""
        doc = SimpleDocTemplate(file_path, pagesize=A4, 
                               rightMargin=0.5*inch, leftMargin=0.5*inch,
                               topMargin=0.5*inch, bottomMargin=0.5*inch)
        
        story = []
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            textColor=colors.HexColor('#003366'),
            alignment=1,
            spaceAfter=10
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=12,
            textColor=colors.HexColor('#003366'),
            spaceAfter=6
        )
        
        story.append(Paragraph(f"TIMETABLE - TEACHER: {display_name}", title_style))
        story.append(Spacer(1, 0.2*inch))
        
        # Generate grid timetable
        grid_table = self._generate_grid_timetable("Teacher", teacher_short_name, heading_style, 
                                                   display_name=display_name)
        if grid_table:
            story.extend(grid_table)
        else:
            story.append(Paragraph("No classes scheduled for this teacher.", styles['Normal']))
        
        doc.build(story)
    
    def generate_classroom_pdf(self, file_path: str, classroom_code: str, display_name: str):
        """Generate PDF for a single classroom's timetable"""
        doc = SimpleDocTemplate(file_path, pagesize=A4, 
                               rightMargin=0.5*inch, leftMargin=0.5*inch,
                               topMargin=0.5*inch, bottomMargin=0.5*inch)
        
        story = []
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            textColor=colors.HexColor('#003366'),
            alignment=1,
            spaceAfter=10
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=12,
            textColor=colors.HexColor('#003366'),
            spaceAfter=6
        )
        
        story.append(Paragraph(f"TIMETABLE - CLASSROOM: {display_name}", title_style))
        story.append(Spacer(1, 0.2*inch))
        
        # Generate grid timetable
        grid_table = self._generate_grid_timetable("Classroom", classroom_code, heading_style,
                                                   display_name=display_name)
        if grid_table:
            story.extend(grid_table)
        else:
            story.append(Paragraph("No classes scheduled for this classroom.", styles['Normal']))
        
        doc.build(story)
