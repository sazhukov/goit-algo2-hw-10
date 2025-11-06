from typing import Set, List, Dict, Any, Optional

class Teacher:
    """
    A class representing a teacher and their qualifications.
    """
    def __init__(self, first_name: str, last_name: str, age: int, email: str, can_teach_subjects: Set[str]):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        # Attribute to store assigned subjects in the final schedule
        self.assigned_subjects: Set[str] = set()

    def __repr__(self):
        return f"Teacher({self.first_name} {self.last_name}, Age: {self.age}, Subjects: {self.can_teach_subjects})"

def create_schedule(subjects: Set[str], teachers: List[Teacher]) -> List[Teacher]:
    """
    Creates a lesson schedule using the greedy set cover algorithm.

    At each step, the teacher who covers the largest number of uncovered subjects is chosen.
    If the number of covered subjects is the same, the youngest teacher is chosen.

    :param subjects: The set of all subjects to be covered.
    :param teachers: A list of all available teachers.
    :return: A list of selected teachers with their assigned subjects.
    """
    uncovered_subjects = subjects.copy()
    final_schedule: List[Teacher] = []
    
    # Use a copy of the teachers list to avoid modifying the original
    available_teachers = list(teachers)

    while uncovered_subjects:
        best_teacher: Optional[Teacher] = None
        max_covered_count = 0
        
        for teacher in available_teachers:
            # Find subjects that this teacher can cover and that are not yet covered
            subjects_covered_by_candidate = teacher.can_teach_subjects.intersection(uncovered_subjects)
            current_covered_count = len(subjects_covered_by_candidate)

            # Greedy choice
            if current_covered_count > max_covered_count:
                # 1. Primary criterion: the largest number of uncovered subjects
                max_covered_count = current_covered_count
                best_teacher = teacher
            elif current_covered_count == max_covered_count and current_covered_count > 0:
                # 2. Tie-breaker criterion: the youngest age
                if best_teacher is None or teacher.age < best_teacher.age:
                    best_teacher = teacher

        # If no teacher can cover new subjects at this step, but uncovered subjects remain, then coverage is impossible.
        if best_teacher is None or max_covered_count == 0:
            # Acceptance Criterion 2: Impossible to cover all subjects
            # Since we remove the selected teacher, this case should cover the situation 
            # where the remaining uncovered subjects cannot be covered by any of the available teachers.
            # If `uncovered_subjects` is not empty and `max_covered_count == 0`, break.
            break

        # Teacher assignment
        # Determine which subjects they will teach
        assigned = best_teacher.can_teach_subjects.intersection(uncovered_subjects)
        
        # Update the assigned subjects attribute for output
        best_teacher.assigned_subjects = assigned
        
        # Update the set of uncovered subjects
        uncovered_subjects -= assigned

        # Add the teacher to the final schedule and remove from available list
        final_schedule.append(best_teacher)
        available_teachers.remove(best_teacher)


    # Acceptance Criterion 1: Check if all subjects were covered
    if uncovered_subjects:
        # Return an empty list to indicate that the schedule cannot be created
        return []

    return final_schedule

if __name__ == '__main__':
    # Set of subjects
    subjects: Set[str] = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}
    
    # Creating the list of teachers
    teachers = [
        Teacher("Олександр", "Іваненко", 45, "o.ivanenko@example.com", {'Математика', 'Фізика'}),
        Teacher("Марія", "Петренко", 38, "m.petrenko@example.com", {'Хімія'}),
        Teacher("Сергій", "Коваленко", 50, "s.kovalenko@example.com", {'Інформатика', 'Математика'}),
        Teacher("Наталія", "Шевченко", 29, "n.shevchenko@example.com", {'Біологія', 'Хімія'}),
        Teacher("Дмитро", "Бондаренко", 35, "d.bondarenko@example.com", {'Фізика', 'Інформатика'}),
        Teacher("Олена", "Гриценко", 42, "o.grytsenko@example.com", {'Біологія'}),
    ]
    
    # Calling the schedule creation function
    schedule = create_schedule(subjects, teachers)

    # Schedule output (Acceptance Criterion 3)
    if schedule:
        # Acceptance Criterion 1: Check if all subjects are covered
        all_assigned_subjects = set()
        for teacher in schedule:
            all_assigned_subjects.update(teacher.assigned_subjects)
            
        if all_assigned_subjects == subjects:
            print("Розклад занять успішно складено (всі предмети покриті):")
            for teacher in schedule:
                # Виведення інформації про обраних викладачів
                print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
                # Виведення призначених предметів (Критерій прийняття 3)
                print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
        else:
            # This should be impossible with a correctly working algorithm, 
            # but is added for internal verification.
            print("Помилка: Розклад не покриває всі предмети.")
            
    else:
        # Acceptance Criterion 2: Impossible to cover all subjects
        print("Неможливо покрити всі предмети наявними викладачами.")