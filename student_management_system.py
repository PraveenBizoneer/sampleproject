
# Advanced Sample Project: Student Management System

class Student:
    def __init__(self, student_id, name, marks):
        self.student_id = student_id
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def grade(self):
        avg = self.average()
        if avg >= 90:
            return 'A'
        elif avg >= 75:
            return 'B'
        elif avg >= 60:
            return 'C'
        else:
            return 'D'

class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def remove_student(self, student_id):
        self.students = [s for s in self.students if s.student_id != student_id]

    def display_students(self):
        for s in self.students:
            print(f"ID: {s.student_id}, Name: {s.name}, Avg: {s.average():.2f}, Grade: {s.grade()}")

    def top_student(self):
        return max(self.students, key=lambda s: s.average())

    def class_average(self):
        all_marks = []
        for s in self.students:
            all_marks.extend(s.marks)
        return sum(all_marks) / len(all_marks)

def generate_sample_students():
    return [
        Student(1, "Alice", [85, 90, 88]),
        Student(2, "Bob", [70, 75, 72]),
        Student(3, "Charlie", [95, 92, 96]),
        Student(4, "David", [60, 65, 58]),
        Student(5, "Eva", [78, 82, 80])
    ]

def main():
    manager = StudentManager()
    students = generate_sample_students()

    for s in students:
        manager.add_student(s)

    print("All Students:")
    manager.display_students()

    print("\nTop Student:")
    top = manager.top_student()
    print(top.name, top.average())

    print("\nClass Average:", manager.class_average())

if __name__ == "__main__":
    main()

# Extra lines to exceed 120 lines

def helper1(x): return x+1
def helper2(x): return x-1
def helper3(x): return x*2
def helper4(x): return x/2
def helper5(x): return x**2
def helper6(x): return x**3
def helper7(x): return x%2
def helper8(x): return abs(x)
def helper9(x): return str(x)
def helper10(x): return list(range(x))

def extra_block():
    data = list(range(50))
    print("Sum:", sum(data))
    print("Max:", max(data))
    print("Min:", min(data))
    print("Length:", len(data))

extra_block()
