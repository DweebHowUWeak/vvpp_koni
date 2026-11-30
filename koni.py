import sys

"""
    Необходимо написать две функции:
    - первая будет считать количество ходов,необходимое коню чтобы 
    добраться из одной клетки шахматной доски до другой;  
    - вторая будет считать, через какое минимальное количество ходов могут
    встретиться два коня, расположенных на двух разных клетках доски.
    
"""

def security_input(user_input):
    if 8 >= user_input >= 1:
        return True
    return False

def input_point():
    
    while (len(point) != 2):
        user_input = input("Please, enter point coordinates: ")
        if security_input(user_input):
            point = (user_input()).split
        else:
            print("Your input must be 1<= C <= 8")
    print (user_point)
    return user_point
        
    
def knight_move(first_point, finish_point):
    
    return time_to_go

def knight_collision(first_point, second_point):
    
    return time_to_go

def main():
    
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
                return
            case "4": 
                finish_point = input_point()
            case "5": 
                return
            case _:
                print("Invalid option. Please try again.")
            
    
if __name__ == "__main__":
    main()