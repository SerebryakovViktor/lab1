groupmates = [ 
 { 
 "name": "Александр", 
 "surname": "Иванов", 
 "exams": ["Информатика", "ЭЭиС", "Web"], 
 "marks": [4, 3, 5] 
 }, 
 { 
 "name": "Иван", 
 "surname": "Петров", 
 "exams": ["История", "АиГ", "КТП"], 
 "marks": [4, 4, 4] 
 }, 
 { 
 "name": "Кирилл", 
 "surname": "Смирнов", 
 "exams": ["Философия", "ИС", "КТП"], 
 "marks": [5, 5, 5] 
 }
] 
def filter_students_by_average_marks(students_list, min_average_marks):
 print(u"Имя".ljust(15), u"Фамилия".ljust(10),  u"Экзамены".ljust(30), u"Оценки".ljust(20)) 
 for student in students_list: 
    print(student["name"].ljust(15),  
student["surname"].ljust(10), str(student["exams"]).ljust(30),  str(student["marks"]).ljust(20)) 
    filtered_students = []
    for student in students_list:
      if student['marks']:
        average_marks = sum(student['marks'])/len(student['marks'])
        if average_marks >= min_average_marks:
                filtered_students.append(student)
    return filtered_students
user_input = input("Введите минимальный требуемый средний балл (например, 4.0 или 3.5): ")
try:
    min_score_threshold = float(user_input)
    excellent_students = filter_students_by_average_marks(groupmates, min_score_threshold)
finally:
    print(f"\nСтуденты со средним баллом >= {min_score_threshold}:")
    if excellent_students:
        for student in excellent_students:
            print(f"- {student['name']}")
