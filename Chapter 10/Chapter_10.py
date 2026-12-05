import random

class Student:

    # Create a student object
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores

    # Exercise 1: Test for equality
    def __eq__(self, other):
        return self.name == other.name

    # Test for less than
    def __lt__(self, other):
        return self.name < other.name

    # Test for greater than or equal to
    def __ge__(self, other):
        return self.name >= other.name

    # Display student information
    def __str__(self):
        return f"Name: {self.name}, Scores: {self.scores}"


def main():

    # Exercise 1: Create student objects
    student1 = Student("Alice", [90, 85, 95])
    student2 = Student("David", [80, 75, 90])
    student3 = Student("Alice", [90, 85, 95])

    # Test the comparison operators
    print("Exercise 1:")
    print("Equality:", student1 == student3)
    print("Less than:", student1 < student2)
    print("Greater than or equal to:", student2 >= student1)

    # Exercise 2: Create a list of students
    students = [
        Student("David", [80, 75, 90]),
        Student("Alice", [90, 85, 95]),
        Student("Emma", [95, 90, 85]),
        Student("Brian", [75, 80, 85])
    ]

    # Shuffle the students
    random.shuffle(students)

    print("\nExercise 2:")
    print("Before sorting:")

    for student in students:
        print(student)

    # Sort students by name
    students.sort()

    print("\nAfter sorting:")

    for student in students:
        print(student)


if __name__ == "__main__":
    main()
