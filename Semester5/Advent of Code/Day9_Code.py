with open("Day9_Input.txt", "r", encoding="utf-8") as file:
    rows = file.read().splitlines()
    Field = []
    Hash_count = 0
    for row in rows:
        Field.append([c for c in row])
        Hash_count += row.count("#")    

max_column = len(Field[0]) - 1
max_row = len(Field) - 1

direction_dict = {
    "|": [True, True, False, False],
    "J": [True, False, True, False],
    "L": [True, False, False, True],
    "7": [False, True, True, False],
    "F": [False, True, False, True],
    "-": [False, False, True, True]
}

blocked_dict = {
    0: ["-", "F", "7"],
    1: ["-", "J", "L"],
    2: ["|", "F", "L"],
    3: ["|", "7", "J"],
}

forced_dict = {
    0: ["|", "L", "J"],
    1: ["|", "F", "7"],
    2: ["-", "J", "7"],
    3: ["-", "L" ,"F"],
}

def top_impossible(row, column):
    if row == 0:
        return True
    
    char_above = Field[row-1][column]
    if char_above in ["L", "J", "#", "-"]:
        return True
    return False
    
def top_forced(row, column):
    if row == 0:
        return False
    
    char_above = Field[row-1][column]
    if char_above in ["F", "|", "7"]:
        return True
    return False

def bot_impossible(row, column):
    if row == max_row:
        return True
    
    char_below = Field[row+1][column]
    if char_below in ["F", "-", "#", "7"]:
        return True
    return False

def bot_forced(row, column):
    if row == max_row:
        return False

    char_below = Field[row+1][column]
    if char_below in ["L", "|", "J"]:
        return True
    return False

def left_impossible(row, column):
    if column == 0:
        return True

    char_left = Field[row][column-1]
    if char_left in ["|", "J", "7", "#"]:
        return True
    return False

def left_forced(row, column):
    if column == 0:
        return False

    char_left = Field[row][column-1]
    if char_left in ["-", "F", "L"]:
        return True
    return False

def right_impossible(row, column):
    if column == max_column:
        return True

    char_right = Field[row][column+1]
    if char_right in ["|", "F", "L", "#"]:
        return True
    return False

def right_forced(row, column):
    if column == max_column:
        return False

    char_right = Field[row][column+1]
    if char_right in ["-", "7", "J"]:
        return True
    return False    

def get_status(row, column):
    return ([top_impossible(row, column),
             bot_impossible(row, column),
             left_impossible(row, column),
             right_impossible(row, column),
             top_forced(row, column),
             bot_forced(row, column),
             left_forced(row, column),
             right_forced(row, column)])

def map_status(status):
    possible = ~status[:4]
    forced = status[4:]
    
    if sum(possible) == 2:
        return [key for key in direction_dict.keys() if direction_dict[key] == possible][0]
    if sum(forced) == 2:
        return [key for key in direction_dict.keys() if direction_dict[key] == forced][0]
    return "."   

def loop_runner(start_row, start_col):
    row = start_row
    col = start_col
    
    direction = direction_dict[Field[row][col]]
    for idx, value in enumerate(direction):
        if value:
            direction[idx] = False
            break
    
    loop_length = 0
    while True:
        
        # make step in direction and invert outgoing to incoming direction for
        # finding the next direction
        if direction[0]:
            row -=1
            direction[0] = False
            direction[1] = True
        elif direction[1]:
            row +=1
            direction[0] = True
            direction[1] = False
        elif direction[2]:
            col -=1
            direction[2] = False
            direction[3] = True
        elif direction[3]:
            col +=1
            direction[2] = True
            direction[3] = False
        
        next_char = Field[row][col]
        if next_char == ".":
            return 0
        
        new_dir = direction_dict[next_char]
        direction = [a ^ b for a, b in zip(direction, new_dir)]
        loop_length += 1 
        if (row == start_row and col == start_col):
            break
    return loop_length

         
def Task1():
    
    changes = 1
    while changes != 0:
        changes = 0
        for row_idx, row in enumerate(Field):
            for col_idx, char in enumerate(row):
                if char != ".":
                    continue
                
                status = get_status(row_idx, col_idx)
                if sum(status) < 2:
                    continue
                
                new_char = map_status(status)
                if new_char != ".":
                    Field[row_idx][col_idx] = new_char
                    changes += 1
    
def Task2():
    while not(loop_runner(0,0)):
        for row_idx, row in enumerate(Field):
            for col_idx, char in enumerate(row):
                if char != ".":
                    continue
                status = get_status(row_idx, col_idx)
                impossible = status[:4]
                forced = status[4:]
                if any(impossible) and any(forced):
                    blocked_idx = impossible.index(True)
                    forced_idx = forced.index(True)
                    chars_to_try = [char for char in blocked_dict[blocked_idx] 
                                    if char in forced_dict[forced_idx]]
                    new_char = check_chars_for_loop(chars_to_try)
                    if len(new_char) == 1:
                        Field[row_idx][col_idx] = char
                        

    time_sum = 0
    costs = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    for row_idx, row in enumerate(Field):
        print(row)
        for col_idx, char in enumerate(row):
            if char in [".", "#"]:
                continue
            time_sum += costs[char] * (1+ row_idx + col_idx * 1000)
    
    print(time_sum)

Task1()