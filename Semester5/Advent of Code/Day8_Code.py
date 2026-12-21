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


def char_at(index, seed_len):

    # you add x chars in step x every time
    # so start of x + 1 is seed_len + every added length before which is sum over 1 to x
    # block_start = seed_len + k*(k+1)//2

    # find biggest k where block start <= index
    # index >= seed_len + k*(k+1)//2
    # 0 >= k² + k + 2(seed_len - index)
    # pq: -1/2 +- sqrt((1/2)² + 2(index - seed_len))
    # check between zeros with k = -1/2:
    # 1/4 - 1/2 + 2(seed_len - index) = -1/4 + 2*(seed_len - index)
    #                                             ^
    #                                             negative for index > seed 
    #                                             we stop this function anyways if that is the case since we found our char then
    # therefore between zeros is negative and the region that fulfills the inequality
    # so we take the bigger zero and round it down
    #     k = -1/2 + isqrt(1/4 + 2*(index - seed_len))
    # <=> k = (-1 + isqrt(1 + 8*(index - seed_len))) // 2
    
    pos = index
    while pos >= seed_len:
        k = (-1 + isqrt(1 + 8*(pos - seed_len))) // 2
        
        block_start = seed_len + k*(k+1)//2

        # offset in appended block = position - start of appended block
        offset_in_reversed = pos - block_start

        # pos in block that was copied = start of excerpt block + length of excerpt block - offset in reversed excerpt
        pos = k + k - offset_in_reversed
    return seed[pos]

print("".join([char_at(offset + password_start, len(seed)) for offset in range(password_length)]))
password_start += 100000000000000
print("".join([char_at(offset + password_start, len(seed)) for offset in range(password_length)]))