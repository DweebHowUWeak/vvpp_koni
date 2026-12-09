import sys

"""
    Необходимо написать две функции:
    - первая будет считать количество ходов,необходимое коню чтобы 
    добраться из одной клетки шахматной доски до другой;  
    - вторая будет считать, через какое минимальное количество ходов могут
    встретиться два коня, расположенных на двух разных клетках доски.
    
"""

def security_input(user_input):
    """Проверка безопасности ввода пользователя."""
    if len(user_input) <= 2:
        for number in user_input:
            if number.isnumeric() and 8 >= int(number) >= 1:
                return True
            return False
    else:
        print("Coordinates of chess horse can have only 2 points")
        return False

def security_for_point(point):
    """Проверка безопасности координат точки."""
    return 1 <= point[0] <= 8 and 1 <= point[1] <= 8


def input_point():
    """Инициализация координат точки пользователем."""
    point = []
    while (len(point) != 2):
        user_input = input("Please, enter point coordinates: ").split(' ')
        if security_input(user_input):
            for number in user_input:
                point = point + [int(number)]
        else:
            print("Your input must be 1<= C <= 8")
    user_point = tuple(point)
    print (user_point)
    return user_point
        
    
def knight_move(first_point, finish_point):
    """ Функция для нахождения минимального количества
    ходов коня от первой точки до второй."""
    moves = [(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1),
             (-1, -2), (1, -2), (2, -1)]
    queue = [(first_point, 0)]
    visited = set()
    visited.add(first_point)
    for current_point, time_to_go in queue:
        if current_point == finish_point:
            break
        for move in moves:
            next_point = (current_point[0] + move[0],
                          current_point[1] + move[1])
            if security_for_point(next_point) and next_point not in visited:
                visited.add(next_point)
                queue.append((next_point, time_to_go + 1))
    print(
        "Minimum number of moves to reach "
        f"{finish_point} from {first_point}: {time_to_go}"
    )
    return time_to_go

def knight_collision(first_point, second_point):
    """ Функция для нахождения минимального количества
    ходов коней, чтобы встретиться на одной клетке."""
    moves = [(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1),
             (-1, -2), (1, -2), (2, -1)]
    queue = [(first_point, second_point, 0)]
    visited = set()
    visited.add((first_point, second_point))
    for current_first, current_second, time_to_go in queue:
        if current_first == current_second:
            break
        for move in moves:
            next_first = (current_first[0] + move[0],
                          current_first[1] + move[1])
            next_second = (current_second[0] + move[0],
                           current_second[1] + move[1])
            if (security_for_point(next_first) and
                security_for_point(next_second) and
                (next_first, next_second) not in visited):
                visited.add((next_first, next_second))
                queue.append((next_first, next_second, time_to_go + 1))
    print(
        f"Minimum number of moves for knights to meet: {time_to_go}"
    )   
            
    return time_to_go

def main():
    """ Основное меню программы."""
    print("Program for some action with your's horse chess figure")
    
    while True:
        print ("\nMenu:")
        print("1. Initialize your start position")
        print("-" * 10)
        print("2. Initialize start position second figure")
        print("3. Find when you're meet with second figure")
        print("-" * 10)
        print("4. Initialize finish position")
        print("5. Find the way to finish")
        print("-" * 10)
        print("0. Exit")
        
        menu_item = input("Choose an option:")
        
        match menu_item:
            case "0":
                print ("GoodBay!")
                sys.exit(0)
            case "1":
                first_point = input_point()
            case "2":
                second_point = input_point()
            case"3":
                knight_collision(first_point, second_point)
            case "4": 
                finish_point = input_point()
            case "5": 
                knight_move(first_point, finish_point)
            case _:
                print("Invalid option. Please try again.")
            
    
if __name__ == "__main__":
    main()