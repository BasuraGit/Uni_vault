from collections import defaultdict, deque
import time

with open("Day6_Input.txt", "r", encoding="utf-8") as file:
    Instruction_file = file.read()
Instructions = Instruction_file.splitlines()
    
partner_dict = defaultdict(set)   

def add_connections(Instruction: str):
    starter, partners = Instruction.split("-")
    partners = partners.split(",")

    for partner in partners:
        partner_dict[starter].add(partner)
        partner_dict[partner].add(starter)
    
def Task1():
    for Instruction in Instructions:
        add_connections(Instruction)
    
    
    by_partner_count = defaultdict(list)
    for node, partners in partner_dict.items():
        by_partner_count[len(partners)].append(node)

    corner_nodes = by_partner_count[2]
    edge_nodes   = set(by_partner_count[3])
    
    top_row = [corner_nodes[0]]
    first_edge_node = next(iter(partner_dict[top_row[0]]))
    top_row.append(first_edge_node)
    
    visited = {top_row[0], first_edge_node}
    queue = deque([first_edge_node])
    
    # print(partner_dict[top_row[0]])
    
    while queue:
        current_node = queue.pop()
        
        candidates = [partner for partner in partner_dict[current_node] if 
                        partner not in visited 
                        and 
                        partner in edge_nodes]

        if candidates:
            [next_node] = candidates
            top_row.append(next_node)
            visited.add(next_node)
            queue.append(next_node)
    
        

        candidates = [corner for corner in corner_nodes if corner not in visited and corner in partner_dict[current_node]]
        if candidates: 
            [next_corner] = candidates
            top_row.append(next_corner)
            visited.add(next_corner)
                
    # top row built
    # Prepare Grid 2 dimensional List
    layout = [top_row]
    
    # Iterate over rows from left to Right and add last unvisited Partner node below nodes   
    queue = deque([top_row])
    while queue:
        current_row = queue.pop()
        next_row = []
        for node in current_row:
            # add unvisited nodes per node partner list (top,left,right are already visited if they exist) to row below in order 
            # of nodes in the current row and set them as visited
            candidates = [node_below for node_below in partner_dict[node] if node_below not in visited]
            
            if candidates: 
                [node_in_next_row] = candidates
                next_row.append(node_in_next_row)
                visited.add(node_in_next_row)
        
        if len(next_row) != 0:
            layout.append(next_row)
            queue.append(next_row)
        
        # for row in layout:
        #     print(row)
        # time.sleep(1)

    return layout
   
    
def Task2(layout):
    rows = len(layout)
    cols = len(layout[0])
    
    row_idxs = {}
    col_idxs = {}
    for node_id in ["1","2","3","2026"]:
        for row_idx, row in enumerate(layout):
            candidates = [idx for idx, value in enumerate(row) if value == node_id]
            if candidates:
                [col_idxs[node_id]] = candidates
                row_idxs[node_id] = row_idx
    
    transforms = [
                    lambda r, c: ( r,  c), lambda r, c: ( r, -c),
                    lambda r, c: (-r,  c), lambda r, c: (-r, -c),
                    lambda r, c: ( c,  r), lambda r, c: ( c, -r),
                    lambda r, c: (-c,  r), lambda r, c: (-c, -r),
                    ]
    
    for transform in transforms:
        trans_1 = transform(row_idxs["1"], col_idxs["1"])
        offset_row, offset_col = 47 - trans_1[0], 30 - trans_1[1]
        trans_2 = transform(row_idxs["2"], col_idxs["2"])
        offset_2 = trans_2[0] + offset_row, trans_2[1] + offset_col
        trans_3 = transform(row_idxs["3"], col_idxs["3"])
        offset_3 = trans_3[0] + offset_row, trans_3[1] + offset_col
        
        if offset_3 != (56,35) or offset_2 != (29,59):
            continue
        
        trans_6 = transform(row_idxs["2026"], col_idxs["2026"])
        offset_6 = trans_6[0] + offset_row, trans_6[1] + offset_col

    print(offset_6)

Task2(Task1())