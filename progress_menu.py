'''
Написать программу "успеваемость". Пользователь вводит 10 оценок студента.
Оценки 1-12. Реализовать меню для пользователя:
1. Вывод оценок (вывод содержимого списка)
2. Пересдача экзамена(пользователь вводит номер элемента списка и новую оценку)
3. Выходит ли стипендия (стипендия выходит, если средний балл не ниже 10.7)
4. Вывод отсортированного списка оценок: по возврастанию и убыванию.
'''

print(f'Программа \"Успеваемость\"')
print(f'Введите список 10 оценок студента (баллы от 1 до 12)')
count = 0
mark_list = []
while count < 10:
    count += 1
    try:
        mark = int(input(f'{count}-я оценка: '))
        if 1 <= mark <= 12 :
            mark_list.append(mark)
        else:
            while mark > 12 or mark < 1:
                print(f'Укажите оценку в интервале от 1 до 12!')
                break
            count -=1
    except ValueError:
        print(f'Неверный тип данных!')
        count -= 1
        continue
while True:
    option = input('Выберите действие: \n'
                '1. Вывод оценок\n'
                '2. Пересдача экзамена\n'
                '3. Стипендия\n'
                '4. Сортировка списка оценок\n'
                '5. Выход из программы\n'
                'Номер: ')
    match option:
        case '1': print(f'Вывод оценок: {mark_list}')
        case '2':
            index = int(input('Определите номер элемента списка: '))
            while index > 9 or index < 0:
                print(f'Неверно указан индекс!')
                index = int(input('Определите номер элемента списка: '))
            else:
                new_mark = int(input('Внесите новую оценку: '))
                mark_list.pop(index)
                mark_list.insert(index, new_mark)
                print(f'Обновленный список: {mark_list}')
        case '3':
            average = sum(mark_list) / len(mark_list)
            if average > 10.7:
                print(f'Стипендия назначена!')
            else:
                print(f'Стипендия не назначена!')
            print(f'Обновленный список: {mark_list}')
        case '4':
            sorting = input('В каком порядке отсортировать список?\n'
                            '1. по Возрастанию\n'
                            '2. по Убыванию\n'
                            'Номер: ')
            match sorting:
                case '1':
                    d = sorted(mark_list)
                    print(f'Сортировка по возрастанию: {d}')
                case '2':
                    b = sorted(mark_list, reverse=True)
                    print(f'Сортировка по возрастанию: {b}')
        case '5':
            print(f'Выход из программы \"Успеваемость\" ')
            break






















