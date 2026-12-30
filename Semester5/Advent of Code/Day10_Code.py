import time
from collections import deque

def split_groups(Input):
    splits = [-1]
    groups = []
    splits.extend([index for index, line in enumerate(Input) if len(line) < 4])
    for index, split in list(enumerate(splits))[1:]:
        groups.append(Input[splits[index-1]+1:split])
    return groups


def split_fields(group):
    splits = []
    for col_idx in range(len(group[0])):
        excerpt = []
        for row in group:
            excerpt.extend([char for index, char in enumerate(row) if index == col_idx])

        if all(char == "#" for char in excerpt):
            splits.append(col_idx)

    fields = []
    for index, split in list(enumerate(splits))[1:]:
        field = []
        for row in group:
            field.append(row[splits[index-1]:split+1])
        fields.append(field)
    return(fields)


def find_neighbours(node):
    x,y = node
    return [(x-1,y), (x+1,y), (x, y-1), (x,y+1)]


def find_shortest_path(field):
    start = (1,1)
    end = (len(field[0])-2,  len(field)-2)

    cost_dict = {start: 0}
    pred_dict = {}
    open_list = deque([start])
    closed_list = set()

    while open_list:
        current_node = open_list.popleft()

        if current_node == end:
            return cost_dict[current_node]
        
        valid_nexts = [neighbour for neighbour in 
                       find_neighbours(current_node) 
                       if field[neighbour[0]][neighbour[1]] != "#"]
    
        closed_list.add(current_node)

        for nexts in valid_nexts:
            if nexts in closed_list:
                continue
            new_cost = cost_dict[current_node] + 1

            if nexts in cost_dict.keys():
                cost_dict[nexts] = min(cost_dict[nexts], new_cost) 
            else:
                cost_dict[nexts] = new_cost
                open_list.append(nexts)

    return 1

def Task1():
    with open("Day10_Input.txt","r",encoding="utf-8") as file:
        Input = file.read().splitlines()
    
    groups = split_groups(Input)
    fields = []
    for group in groups:
        fields.append(split_fields(group))

    total_prod = 1
    for group in fields:
        group_sum  = 0
        for field in group:
            field_cost = find_shortest_path(field)
            print(field)
            print(field_cost)
            group_sum += field_cost
        total_prod *= group_sum

    print(total_prod)


Task1()