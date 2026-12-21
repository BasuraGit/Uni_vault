from collections import deque

buttons = [ lambda x: append(7, x), 
            lambda x: multiply(5, x),
            lambda x: replace(1, 9, x),
            lambda x: divide(3, x),
            lambda x: octize(x),
            lambda x: replace(0, 5, x),
            lambda x: append(9, x),
            lambda x: multiply(9, x),
            lambda x: shorten(x)
]

def append(number, current_value):
    
    if int(current_value) == 0:
        return str(number)
    
    apped = str(current_value) + str(number)
    
    return apped if len(apped) <= 4 else current_value

def multiply(number, current_value):
    multipli = str(int(current_value) * int(number))
    
    return multipli if len(multipli) <= 4 else current_value 

def divide(number, current_value):
    return str(int(current_value) // int(number))

def replace(From, To, current_value):
    return str(current_value).replace(str(From), str(To))

def octize(current_value):
    octal = oct(int(current_value))
    octal = octal[2:]
    return octal if len(octal) <= 4 else current_value

def shorten(current_value):
    if len(current_value) == 1:
        return "0"
    return str(current_value)[:-1]

def Task1():
    possible_numbers = set()
    
    for button1 in buttons:
        for button2 in buttons:
            for button3 in buttons:
                number = button3(button2(button1("0")))
                possible_numbers.add(int(number))
    
    total_sum = 0
    for number in possible_numbers:
        total_sum += number 
    print(total_sum)
    
    
def Task2():
        
    start = "0"
    visited = {start}
    queue = deque([start])
        
    while queue:
        current_value = queue.popleft()
        for button in buttons:
            new_value = button(current_value)
            if new_value not in visited:
                visited.add(new_value)
                queue.append(new_value)
    
    
    total_sum = 0
    for value in visited:
        total_sum += int(value) 
    
    print(total_sum)
    
    
Task2()

