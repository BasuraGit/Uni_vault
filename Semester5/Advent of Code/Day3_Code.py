import time

with open("Day3_Input.txt", "r", encoding="utf-8") as file:
    Forest_file = file.read()
Forest_rows = Forest_file.split()
edge_length =len(Forest_rows[0])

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
    print(box_count)

def Task2():
    box_count = 0
    trees = []
    for row_idx, row in enumerate(Forest_rows):
        trees.extend([(row_idx, idx) for idx, char in enumerate(row) if char == "#"])

    
    for tree_A in trees:
        A_row, A_col = tree_A
        # skip tree if in last row or last column
        if A_row == edge_length or A_col == edge_length:
            continue
        # distance from the tree to the nearest edge (top, left, bottom, right)
        dist_to_edge = min(A_row, A_col, edge_length - A_row, edge_length - A_col)
        for dr in range(1, edge_length - A_row):
            for dc in range(1, edge_length - A_col):
                if dr + dc >= dist_to_edge:


    print(box_count)