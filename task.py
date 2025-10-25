class Teacher:
    def __init__(
        self, 
        first_name: str, 
        last_name: str, 
        age: int, 
        email: str, 
        can_teach_subjects: set[str], 
        assigned_subjects: set[str] = set()
    ):
        self.first_name: str = first_name 
        self.last_name: str = last_name
        self.age: int = age
        self.email: str = email
        self.can_teach_subjects: set[str] = can_teach_subjects
        self.assigned_subjects: set[str] = assigned_subjects


def create_schedule(subjects, teachers) -> [Teacher]:
    return []


TEST_CASES = [
    {
        'label': 'Test 1',
        'subjects': {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'},
        'teachers': [
            Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
            Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', {'Хімія'}),
            Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика'}),
            Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}),
            Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}),
            Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', {'Біологія'})
        ],
        'schedule': [
            Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}, {'Математика', 'Фізика'}),
            Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}, {'Біологія', 'Хімія'}),
            Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика'}, {'Інформатика'}),
        ]
    }
]

def test_create_schedule(test_case: dict):
    label = test_case['label']
    teachers = test_case['teachers']
    subjects = test_case['subjects']
    expected_schedule = test_case['schedule']

    schedule = create_schedule(subjects, teachers)    
    assert schedule == expected_schedule, f"{label} - Розклад занять не збігається"

    if schedule:
        print(f"{label} - Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")


if __name__ == '__main__':
    for test_case in TEST_CASES:
        test_create_schedule(test_case)
