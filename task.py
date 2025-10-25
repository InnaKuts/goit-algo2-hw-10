from dataclasses import dataclass, field

@dataclass
class Teacher:
    first_name: str
    last_name: str
    age: int
    email: str
    can_teach_subjects: set[str]
    assigned_subjects: set[str] = field(default_factory=set)


def create_schedule(subjects: set[str], teachers: list[Teacher]) -> list[Teacher]:
    subjects_bag = set(subjects)
    teachers_bag = list(teachers)
    result = []
    while subjects_bag and teachers_bag:
        max_coverage_teacher = max(
            teachers_bag, 
            key=lambda teacher: (
                len(subjects_bag.intersection(teacher.can_teach_subjects)),
                -teacher.age
            )
        )
        subjects_covered = subjects_bag.intersection(max_coverage_teacher.can_teach_subjects)
        subjects_bag -= subjects_covered
        max_coverage_teacher.assigned_subjects = subjects_covered
        teachers_bag.remove(max_coverage_teacher)
        result.append(max_coverage_teacher)
    return None if subjects_bag else result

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
            Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}, {'Біологія', 'Хімія'}),
            Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}, {'Фізика', 'Інформатика'}),
            Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}, {'Математика'}),
        ],
    },
    {
        'label': 'Test 2',
        'subjects': {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'},
        'teachers': [
            Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
        ],
        'schedule': None,
    },
    {
        'label': 'Test 3',
        'subjects': {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'},
        'teachers': [
            Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
            Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', {'Хімія'}),
            Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика', 'Фізика'}),
            Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}),
            Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}),
            Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', {'Біологія'})
        ],
        'schedule': [
            Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика', 'Фізика'}, {'Інформатика', 'Математика', 'Фізика'}),
            Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}, {'Біологія', 'Хімія'}),
        ],
    },
    {
        'label': 'Test 4',
        'subjects': {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія', 'Англійська'},
        'teachers': [
            Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
            Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', {'Хімія'}),
            Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика', 'Фізика'}),
            Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}),
            Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}),
            Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', {'Біологія'})
        ],
        'schedule': None,
    },
]

def test_create_schedule(test_case: dict):
    label = test_case['label']
    try:
        schedule = assert_create_schedule(test_case)
        print(f"{label} - Success")
        if schedule:
            print('    Розклад занять:')
            for teacher in schedule:
                print(f'        {teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}')
                print(f'        Викладає предмети: {', '.join(teacher.assigned_subjects)}\n')
        else:
            print('    Неможливо покрити всі предмети наявними викладачами.')
    except AssertionError as e:
        print(f"{label} - Failed. {e}")

def assert_create_schedule(test_case: dict) -> list[Teacher]:
    teachers = test_case['teachers']
    subjects = test_case['subjects']
    expected_schedule = test_case['schedule']

    schedule = create_schedule(subjects, teachers)
    assert schedule == expected_schedule
    return schedule


if __name__ == '__main__':
    for test_case in TEST_CASES:
        test_create_schedule(test_case)
