# TODO Напишите функцию find_common_participants
def find_common_participants(first_group, second_group, separator=','):
    first_set = set(first_group.split(separator))
    second_set = set(second_group.split(separator))
    common = first_set & second_set
    return sorted(common)

participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

result = find_common_participants(participants_first_group, participants_second_group, "|")
print(result) # TODO Провеьте работу функции с разделителем отличным от запятой
