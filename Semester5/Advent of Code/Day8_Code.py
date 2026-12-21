from math import isqrt

step = 0
seed = "nrjgmfpv"
password_length = 16
password_start = 1491
string_min_length = password_length + password_start

def extend_string(current_string : str):
    global step
    
    excerpt = current_string[step:2*step+1]
    extended_string = current_string + excerpt[::-1]
    step += 1
    return extended_string


current_string = seed
while len(current_string) <= string_min_length:
    current_string = extend_string(current_string)
    
print(current_string[password_start:password_start + password_length])

