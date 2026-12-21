import time

with open("Day3_Input.txt", "r", encoding="utf-8") as file:
    Forest_file = file.read()
Forest_rows = Forest_file.split()
row_length = len(Forest_rows[0])
col_length = len(Forest_rows)

def is_box_Task1(current_row_idx, current_col_idx, length):
    row_to_check = current_row_idx + length
    if row_to_check >= len(Forest_rows):
        return False
    bl = Forest_rows[row_to_check][current_col_idx] == "#"
    br = Forest_rows[row_to_check][current_col_idx + length] == "#"
    return br and bl

def Task1():
    box_count = 0
    for row_idx, row in enumerate(Forest_rows):
        tree_positions = [idx for idx, char in enumerate(row) if char == "#"]
        # print(tree_positions)
        for tree_pos_idx, tl_idx in enumerate(tree_positions[:-1]):
            lengths_to_check = [tr_idx - tl_idx for tr_idx in tree_positions[tree_pos_idx + 1:]]
            # print(lengths_to_check)
            # time.sleep(1)
            for length in lengths_to_check:
                if is_box_Task1(row_idx, tl_idx, length):
                    box_count += 1
    return box_count

def Task2():
    box_count = 0
    trees = []

    # Generate List of Trees
    for row_idx, row in enumerate(Forest_rows):
        trees.extend([(row_idx, col_idx) for col_idx, char in enumerate(row) if char == "#"])
    
    
    for tree_A in trees:
        A_row, A_col = tree_A
        dist_left = A_row
        dist_bot = col_length - A_col
        
        # skip tree if in last row or last column
        if A_row == row_length or A_col == col_length:
            continue
        
        trees_B_to_check = [(B_row, B_col) for (B_row, B_col) in trees if
                            (B_row >= A_row) and (B_col > A_col)] 
                            # B is in the 90° to the bot right of A, excluding straight down


        for tree_B in trees_B_to_check:
            B_row, B_col = tree_B
            
            dr = B_row - A_row
            dc = B_col - A_col
            
            C_row = B_row - dc
            C_col = B_col + dr
            tree_C = (C_row, C_col)
            
            if not tree_C in trees:
                continue
            
            D_row = C_row - dr
            D_col = C_col - dc
            tree_D = (D_row, D_col)
            
            if not tree_D in trees:
                continue
            
            box_count += 1
    return box_count
    
    
print(f"Only Boxes without turning: {Task1()}")
print()
print(f"All Boxes: {Task2()}")
