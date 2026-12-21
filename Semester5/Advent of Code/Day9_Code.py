with open("Day9_Input.txt", "r", encoding="utf-8") as file:
    Field = file.read().splitlines()

max_column = len(Field[0]) - 1
max_row = len(Field) - 1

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
        return False
    
    char_below = Field[row-1][column]
    if char_below in ["F", "-", "#", "7"]:
        return True
    return False

def bot_forced(row, column):
def left_impossible(row, column):
def left_forced(row, column):
def right_impossible(row, column):
def right_forced(row, column):