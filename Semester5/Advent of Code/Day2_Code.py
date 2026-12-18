import time
import collections

def sort_for_max_distance(str_to_sort):
    inst_letters = [c for c in str_to_sort]
    order = ["r","v","b","g","y","o"]
    counts = collections.Counter(inst_letters)
    print(counts)
    return "".join(c*counts[c] for c in order)


with open("Day2_Input.txt", "r", encoding="utf-8") as file:
    waypoint_string = "roygbvroygbv"
    instruction_string = file.read()

# For Task 2 
instruction_string = sort_for_max_distance(instruction_string)

path_length = 0
for inst_idx in range(len(instruction_string) - 1):

    start_letter = instruction_string[inst_idx]
    end_letter = instruction_string[inst_idx + 1]

    # print(f"start: {start_letter}")
    # print(f"end: {end_letter}")

    start_pos = waypoint_string.find(start_letter)
    end_pos = waypoint_string.find(end_letter, start_pos + 1) 

    # print(f"start pos: {start_pos}")
    # print(f"end pos: {end_pos}")

    distance = end_pos - start_pos
    path_length += distance
    # print(f"current path length: {path_length}")
    # time.sleep(1)
print(f"Final path length: {path_length}")
    


