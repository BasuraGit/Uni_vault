import time 
from collections import deque, defaultdict
import numpy as np

with open("Day7_Input.txt", "r", encoding="utf-8") as file:
    Input = file.read()

information_dict = {}
positions = {}
lines = Input.splitlines()

for line in lines:
    point, information = line.split("is")
    point = point.strip()
    information = information.strip()
    information_dict[point] = information
 
def Task1(): 
        
    unresolved = deque(["SHOVEL"])
    necessary = set(["SHOVEL"])

    while unresolved:
        point = unresolved.pop()
        necessary.add(point)
        if point in positions.keys():
            continue
        
        point_info  = information_dict[point]
        
        
            
        if point_info.startswith("at"):
            _, pos_string = point_info.split()
            pos = [int(pos) for pos in pos_string.split(",")]
            positions[point] = pos   
        
        
        elif point_info.startswith("between"):
            words = point_info.split()
            new_points = words[1], words[3]
            
            points_added = 0
            for new_point in new_points:
                stripped = new_point.strip()
                
                if stripped not in positions.keys():
                    unresolved.append(stripped)
                    points_added += 1
            
            
            if points_added == 0:
                x_pos1, y_pos1 = [value for value in positions[new_points[0]]]
                x_pos2, y_pos2 = [value for value in positions[new_points[1]]]
                x_pos = (x_pos1 + x_pos2) // 2
                y_pos = (y_pos1 + y_pos2) // 2
                positions[point] = (x_pos, y_pos)
                
            
        else:
            vector, new_point = [string.strip() for string in point_info.split("from")]
            
            if new_point in positions.keys():
                x_change, y_change = [int(value) for value in vector.split(",")]
                x_pos, y_pos = positions[new_point]
                
                positions[point] = (x_pos + x_change, y_pos + y_change)
            
            else:
                unresolved.append(new_point)
                
            

    while len(necessary) != len(positions):
        for point in necessary:
            if point in positions.keys():
                continue
                
            point_info = information_dict[point]

            if point_info.startswith("between"):
                words = point_info.split()
                new_points = words[1], words[3]

                
                if all([(new_point in positions.keys()) for new_point in new_points]):
                    x_pos1, y_pos1 = [value for value in positions[new_points[0]]]
                    x_pos2, y_pos2 = [value for value in positions[new_points[1]]]
                    x_pos = (x_pos1 + x_pos2) // 2
                    y_pos = (y_pos1 + y_pos2) // 2
                    positions[point] = (x_pos, y_pos)       
                
            else:
                vector, new_point = [string.strip() for string in point_info.split("from")]
                
                if new_point in positions.keys():
                    x_change, y_change = [int(value) for value in vector.split(",")]
                    x_pos, y_pos = positions[new_point]
                    
                    positions[point] = (x_pos + x_change, y_pos + y_change)

    print(positions["SHOVEL"])
    

def Task2():
    declarations = []
    betweens = []
    vectors = []
    points = set()

    coefficients = []
    solutions = []

    for line in lines:
        words = line.split()
        points.add(words[0])
        
        if words[2] == "at":
            declarations.append(line)
        
        elif words[2] == "between":
            betweens.append(line)
            points.add(words[3])
            points.add(words[5])

        else:
            vectors.append(line)
            points.add(words[4])
    
    coefficients_preset = [point for point in points]
    for decl in declarations:
        words = decl.split()
        equation = np.array(list(map(lambda a: int(a == words[0]), coefficients_preset)))
        solutions.append(np.array([int(value) for value in words[3].split(",")]))
        coefficients.append(equation)
    
    for vect in vectors:
        words = vect.split()
        idx = {p: i for i, p in enumerate(coefficients_preset)}
        equation = np.zeros(len(idx))
        equation[idx[words[0]]] += 1
        equation[idx[words[4]]] -= 1
        coefficients.append(equation)
        solutions.append(np.array([int(value) for value in words[2].split(",")]))
    
    for betw in betweens:
        words = betw.split()
        equation = np.zeros(len(idx))
        equation[idx[words[0]]] -= 2
        equation[idx[words[3]]] += 1
        equation[idx[words[5]]] += 1
        coefficients.append(equation)
        solutions.append(np.array([0,0]))
        
    coefficients = np.array(coefficients)
    solutions = np.array(solutions)
    
    X_isolator = np.array(list(map(lambda a: a == "X", coefficients_preset)))
    solved = np.linalg.lstsq(coefficients, solutions)[0]
    X_pos = solved[coefficients_preset.index("X")]
    
    print(X_pos)


Task2()
            