def ukrainian_latin_sort_key(s: str) -> tuple[int, str]:
    """
    Створює ключ для сортування, який ставить українські літери перед латинськими.
    Повертає кортеж (пріоритет, рядок_в_нижньому_регістрі).
    Пріоритет 0 для українських літер, 1 для всіх інших (латинських).
    """
    first_char_lower = s.lower()[0]
    
    ukrainian_letters = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
    
    if first_char_lower in ukrainian_letters:
        return (0, s.lower())
    else:
        return (1, s.lower())

initial_list = [
    'Python',     
    'apple',      
    'Інформатика',
    'компʼютер',  
    'Їжак',            
    'єнот',            
    'Історія',         
    'іграшка',         
    'Data Science', 
    'Зебра'       
]

print("Заданий список:")
print(initial_list)
print("-" * 30)

sorted_list = sorted(initial_list, key=ukrainian_latin_sort_key)

print("Відсортований список:")
print(sorted_list)