"""
    Игра в крестики-нолики

    Args:
        print_table: печатает таблицу 3×3.
        win_check: проверка завершенности игры
        is_draw:Проверяет, наступила ли ничья
    """


def print_table(table):
    """Печатает игровое поле 3x3"""
    print("    0 1 2")
    for i in range(3):
        row = [table.get((i, j), '-') for j in range(3)]
        print(f"  {i} " + " ".join(row))


def win_check(table, token):
    """Проверяет, выиграл ли игрок с символом token"""
    # Проверка горизонталей
    for i in range(3):
        if table.get((i, 0)) == token and table.get((i, 1)) == token and table.get((i, 2)) == token:
            return True

    # Проверка вертикалей
    for j in range(3):
        if table.get((0, j)) == token and table.get((1, j)) == token and table.get((2, j)) == token:
            return True

    # Проверка диагоналей
    if table.get((0, 0)) == token and table.get((1, 1)) == token and table.get((2, 2)) == token:
        return True
    if table.get((0, 2)) == token and table.get((1, 1)) == token and table.get((2, 0)) == token:
        return True

    return False


def is_draw(table):
    """Проверяет, наступила ли ничья"""
    return all(table.get((i, j)) != '-' for i in range(3) for j in range(3))


# Инициализация игры
print('Приветствую вас за игрой в крестики-нолики')

user_1 = input('Введите имя первого игрока: ')
user_2 = input('Введите имя второго игрока: ')

# Выбор символов
user_token1 = input(f'{user_1}, выберите за кого вы будете играть (X или 0): ').upper()
while user_token1 not in ['X', '0']:
    print('Некорректный выбор. Пожалуйста, выберите X или 0')
    user_token1 = input(f'{user_1}, выберите за кого вы будете играть (X или 0): ').upper()

user_token2 = '0' if user_token1 == 'X' else 'X'
print(f'{user_1} играет за {user_token1}, {user_2} играет за {user_token2}')

# Инициализация поля
table = {(i, j): '-' for i in range(3) for j in range(3)}

# Определяем, кто ходит первым
current_player = user_1
current_token = user_token1
moves_count = 0

print('\nИгра началась!')

# Основной игровой цикл
while True:
    print_table(table)
    print(f'\nХод игрока {current_player} ({current_token})')

    # Получение хода от игрока
    while True:
        try:
            row = int(input('Выберите номер строки (0, 1, 2): '))
            col = int(input('Выберите номер столбца (0, 1, 2): '))

            if row not in [0, 1, 2] or col not in [0, 1, 2]:
                print('Ошибка: координаты должны быть 0, 1 или 2')
                continue

            if table[(row, col)] != '-':
                print('Ошибка: эта клетка уже занята')
                continue

            break
        except ValueError:
            print('Ошибка: введите числа 0, 1 или 2')

    # Делаем ход
    table[(row, col)] = current_token
    moves_count += 1

    # Проверка победы
    if win_check(table, current_token):
        print_table(table)
        print(f'\n🎉 Поздравляем! {current_player} ({current_token}) выиграл(а)! 🎉')
        break

    # Проверка ничьей
    if is_draw(table):
        print_table(table)
        print('\n🤝 Игра окончена! Ничья! 🤝')
        break

    # Смена игрока
    if current_player == user_1:
        current_player = user_2
        current_token = user_token2
    else:
        current_player = user_1
        current_token = user_token1

print('\nСпасибо за игру!')