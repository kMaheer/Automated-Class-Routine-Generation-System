"""
Routine Generation Engine
Implements the scheduling algorithm with conflict detection and seniority prioritization
"""

from typing import List, Dict, Tuple, Set
from models import Classroom, Teacher, Course, Section, Routine, RoutineEntry, TimeSlot, CourseAssignment
import random


class RoutineGenerator:
    """Generates class routines with conflict detection and prioritization"""
    
    DAYS_OF_WEEK = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    WORKING_HOURS = ("08:00", "17:00")  # 8 AM to 5 PM
    
    # Teacher load per rank (hours per week)
    TEACHER_LOADS = {
        "Professor": 16,
        "Associate Prof": 18,
        "Assistant Prof": 20,
        "Lecturer": 22
    }
    
    def __init__(self, classrooms: List[Classroom], teachers: List[Teacher],
                 courses: List[Course], sections: List[Section],
                 course_assignments: List[CourseAssignment] = None):
        self.classrooms = classrooms
        self.teachers = teachers
        self.courses = courses
        self.sections = sections
        self.course_assignments = course_assignments or []
        self.routine = Routine()
        self.classroom_schedule: Dict = {}
        self.teacher_schedule: Dict = {}
        self.section_schedule: Dict = {}
    
    def generate_time_slots(self) -> List[TimeSlot]:
        """Generate all possible 1-hour, 2-hour, and 3-hour time slots for the day"""
        slots = []
        start_h, start_m = 8, 0
        end_h, end_m = 17, 0
        
        start_minutes = start_h * 60 + start_m
        end_minutes = end_h * 60 + end_m
        
        # Generate slots for 1, 2, and 3 hour durations starting each hour
        for hour in range(8, 17):  # 8 AM to 4 PM (last slot ends at 5 PM)
            for duration in [1, 2, 3]:
                slot_start = hour * 60
                slot_end = slot_start + (duration * 60)
                if slot_end <= end_minutes:
                    start_str = f"{slot_start // 60:02d}:{slot_start % 60:02d}"
                    end_str = f"{slot_end // 60:02d}:{slot_end % 60:02d}"
                    slots.append(TimeSlot(start_str, end_str))
        
        return slots
    
    def generate(self) -> Routine:
        """Generate the routine with conflict detection"""
        self.routine = Routine()
        self.routine.course_assignments = self.course_assignments
        self.classroom_schedule = {}
        self.teacher_schedule = {}
        self.section_schedule = {}
        
        # If no course assignments, return early
        if not self.course_assignments:
            self.routine.conflicts.append("ERROR: No course assignments defined. Please assign courses to sections and teachers first.")
            return self.routine
        
        # Sort teachers by seniority (higher level = higher priority)
        sorted_teachers = sorted(self.teachers, key=lambda t: t.seniority_level, reverse=True)
        
        # Generate available time slots
        time_slots = self.generate_time_slots()
        
        # Track teacher hours
        teacher_hours = {t.short_name: 0 for t in self.teachers}
        
        # First, process assignments with scheduled slots (manual scheduling)
        manual_assignments = [a for a in self.course_assignments if a.scheduled_slots]
        auto_assignments = [a for a in self.course_assignments if not a.scheduled_slots]
        
        # Process manual assignments first (each scheduled slot)
        for assignment in manual_assignments:
            for day, time_slot in assignment.scheduled_slots:
                # Find the course
                course = next((c for c in self.courses if c.short_code == assignment.course_code), None)
                if not course:
                    self.routine.conflicts.append(f"Course {assignment.course_code} not found")
                    continue
                
                # Find the teacher
                teacher = next((t for t in sorted_teachers if t.short_name == assignment.teacher_short_name), None)
                if not teacher:
                    self.routine.conflicts.append(f"Teacher {assignment.teacher_short_name} not found")
                    continue
                
                # Find a suitable classroom
                suitable_classroom = self._find_suitable_classroom(
                    assignment.section_name, course, day, time_slot
                )
                
                if suitable_classroom:
                    # Check for conflicts
                    if not self._has_conflicts(
                        assignment.section_name, 
                        teacher.short_name,
                        suitable_classroom.short_code, 
                        day, 
                        time_slot
                    ):
                        # Add entry to routine
                        entry = RoutineEntry(
                            day=day,
                            time_slot=time_slot,
                            section_name=assignment.section_name,
                            course_code=course.short_code,
                            teacher_short_name=teacher.short_name,
                            classroom_code=suitable_classroom.short_code
                        )
                        self.routine.entries.append(entry)
                        
                        # Update schedules
                        self._update_schedules(entry)
                        teacher_hours[teacher.short_name] += time_slot.duration_hours()
                    else:
                        self.routine.conflicts.append(
                            f"Conflict for manual assignment: {assignment.section_name} - {assignment.course_code} on {day} at {time_slot.start_time}"
                        )
                else:
                    self.routine.conflicts.append(
                        f"No suitable classroom for manual assignment: {assignment.section_name} - {assignment.course_code}"
                    )
        
        # Process automatic assignments (no specific day/time)
        for day in self.DAYS_OF_WEEK:
            for assignment in auto_assignments:
                # Find the course
                course = next((c for c in self.courses if c.short_code == assignment.course_code), None)
                if not course:
                    self.routine.conflicts.append(f"Course {assignment.course_code} not found")
                    continue
                
                # Find the teacher
                teacher = next((t for t in sorted_teachers if t.short_name == assignment.teacher_short_name), None)
                if not teacher:
                    self.routine.conflicts.append(f"Teacher {assignment.teacher_short_name} not found")
                    continue
                
                # Check teacher load
                max_hours = teacher.max_hours_per_week
                if teacher_hours[teacher.short_name] >= max_hours:
                    continue
                
                # Find a suitable time slot for this course duration
                suitable_slots = [s for s in time_slots if s.duration_hours() == course.required_duration]
                
                # Shuffle to add variety
                random.shuffle(suitable_slots)
                
                # Try to find a suitable slot without conflicts
                for time_slot in suitable_slots:
                    # Find a suitable classroom
                    suitable_classroom = self._find_suitable_classroom(
                        assignment.section_name, course, day, time_slot
                    )
                    
                    if suitable_classroom:
                        # Check for conflicts
                        if not self._has_conflicts(
                            assignment.section_name, 
                            teacher.short_name,
                            suitable_classroom.short_code, 
                            day, 
                            time_slot
                        ):
                            # Add entry to routine
                            entry = RoutineEntry(
                                day=day,
                                time_slot=time_slot,
                                section_name=assignment.section_name,
                                course_code=course.short_code,
                                teacher_short_name=teacher.short_name,
                                classroom_code=suitable_classroom.short_code
                            )
                            self.routine.entries.append(entry)
                            
                            # Update schedules
                            self._update_schedules(entry)
                            teacher_hours[teacher.short_name] += time_slot.duration_hours()
                            
                            # Move to next assignment
                            break
        
        # Detect remaining conflicts
        self._detect_all_conflicts()
        
        return self.routine
    
    def _find_suitable_classroom(self, section_name: str, course: Course,
                                 day: str, time_slot: TimeSlot) -> Classroom:
        """Find a suitable classroom for a section and course"""
        # Find the section to get its home classroom
        section = next((s for s in self.sections if s.name == section_name), None)
        if not section:
            return None
        
        # First, try to use home classroom
        home_classroom = next((c for c in self.classrooms if c.short_code == section.home_classroom_code), None)
        
        if home_classroom:
            # Check if home classroom matches requirements
            if course.required_room_type is None or home_classroom.room_type == course.required_room_type:
                if home_classroom.capacity >= section.num_students:
                    # Check if available
                    if not self._is_classroom_occupied(home_classroom.short_code, day, time_slot):
                        return home_classroom
        
        # Find alternative classroom
        for classroom in self.classrooms:
            if course.required_room_type and classroom.room_type != course.required_room_type:
                continue
            if classroom.capacity < section.num_students:
                continue
            if not self._is_classroom_occupied(classroom.short_code, day, time_slot):
                return classroom
        
        return None
    
    def _is_classroom_occupied(self, classroom_code: str, day: str, time_slot: TimeSlot) -> bool:
        """Check if a classroom is occupied at a given time"""
        for entry in self.routine.entries:
            if entry.classroom_code == classroom_code and entry.day == day:
                if entry.time_slot.overlaps_with(time_slot):
                    return True
        return False
    
    def _has_conflicts(self, section: str, teacher: str, classroom: str,
                      day: str, time_slot: TimeSlot) -> bool:
        """Check for conflicts before adding an entry"""
        for entry in self.routine.entries:
            if entry.day != day:
                continue
            
            # Section conflict
            if entry.section_name == section and entry.time_slot.overlaps_with(time_slot):
                return True
            
            # Teacher conflict
            if entry.teacher_short_name == teacher and entry.time_slot.overlaps_with(time_slot):
                return True
            
            # Classroom conflict
            if entry.classroom_code == classroom and entry.time_slot.overlaps_with(time_slot):
                return True
        
        return False
    
    def _update_schedules(self, entry: RoutineEntry):
        """Update internal schedule tracking"""
        if entry.classroom_code not in self.classroom_schedule:
            self.classroom_schedule[entry.classroom_code] = []
        self.classroom_schedule[entry.classroom_code].append(entry)
        
        if entry.teacher_short_name not in self.teacher_schedule:
            self.teacher_schedule[entry.teacher_short_name] = []
        self.teacher_schedule[entry.teacher_short_name].append(entry)
        
        if entry.section_name not in self.section_schedule:
            self.section_schedule[entry.section_name] = []
        self.section_schedule[entry.section_name].append(entry)
    
    def _detect_all_conflicts(self):
        """Detect and report all conflicts"""
        conflicts = []
        
        # Check for overlapping sections in same classroom
        for day in self.DAYS_OF_WEEK:
            day_entries = [e for e in self.routine.entries if e.day == day]
            
            for i, entry1 in enumerate(day_entries):
                for entry2 in day_entries[i+1:]:
                    # Classroom conflict
                    if entry1.classroom_code == entry2.classroom_code:
                        if entry1.time_slot.overlaps_with(entry2.time_slot):
                            conflicts.append(
                                f"Classroom conflict: {entry1.classroom_code} on {day} "
                                f"{entry1.time_slot.start_time}-{entry1.time_slot.end_time} "
                                f"and {entry2.time_slot.start_time}-{entry2.time_slot.end_time}"
                            )
                    
                    # Teacher conflict
                    if entry1.teacher_short_name == entry2.teacher_short_name:
                        if entry1.time_slot.overlaps_with(entry2.time_slot):
                            conflicts.append(
                                f"Teacher conflict: {entry1.teacher_short_name} on {day} "
                                f"{entry1.time_slot.start_time}-{entry1.time_slot.end_time} "
                                f"and {entry2.time_slot.start_time}-{entry2.time_slot.end_time}"
                            )
                    
                    # Section conflict
                    if entry1.section_name == entry2.section_name:
                        if entry1.time_slot.overlaps_with(entry2.time_slot):
                            conflicts.append(
                                f"Section conflict: {entry1.section_name} on {day} "
                                f"{entry1.time_slot.start_time}-{entry1.time_slot.end_time} "
                                f"and {entry2.time_slot.start_time}-{entry2.time_slot.end_time}"
                            )
        
        self.routine.conflicts = conflicts
    
    def get_section_timetable(self, section_name: str) -> List[RoutineEntry]:
        """Get timetable for a specific section"""
        return [e for e in self.routine.entries if e.section_name == section_name]
    
    def get_teacher_timetable(self, teacher_short_name: str) -> List[RoutineEntry]:
        """Get timetable for a specific teacher"""
        return [e for e in self.routine.entries if e.teacher_short_name == teacher_short_name]
    
    def get_classroom_timetable(self, classroom_code: str) -> List[RoutineEntry]:
        """Get timetable for a specific classroom"""
        return [e for e in self.routine.entries if e.classroom_code == classroom_code]
    
    def get_course_timetable(self, course_code: str) -> List[RoutineEntry]:
        """Get timetable for a specific course"""
        return [e for e in self.routine.entries if e.course_code == course_code]
