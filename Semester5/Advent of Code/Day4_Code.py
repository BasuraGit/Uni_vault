import time
import collections

def has_conflict(Positions):
    seen = {}
    for position, instr in Positions:
        if seen.setdefault(position, instr) != instr:
            return True
    return False


with open("Day4_Input.txt", "r", encoding="utf-8") as file:
    Barcode_list = file.read()
    
Barcodes = Barcode_list.split()

def Task1():
    # lengths = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    total_cost_sum = 0
    for Barcode in Barcodes:
        Barcode_sum = 1

        Barcode_instr = [(idx, c) for idx, c in enumerate(Barcode) if c != "?"]
        # print(f"Barcode_instr:{Barcode_instr}")
        
        Barcode_instr_counts = collections.Counter(c for idx, c in Barcode_instr)
        
        # Keine oder nur eine verschiedene Instruction
        if len(Barcode_instr_counts) <= 1:
            # lengths[len(Barcode_instr_counts)] += 1
            
            total_cost_sum += Barcode_sum
            continue
        
        for test_length in range(len(Barcode_instr_counts), len(Barcode) + 1):
            
            Positions_in_test_length = [(idx % test_length, instr) for (idx, instr) in Barcode_instr]
            
            if has_conflict(Positions_in_test_length):
                continue
            
            Barcode_sum = test_length
            # lengths[Barcode_sum] += 1
            # print(f"Barcode: {Barcode},  test length: {test_length},  Barcode_sum: {Barcode_sum},  Positions_in_test_length: {Positions_in_test_length}")
            # time.sleep(1)
            
            break
        
        total_cost_sum += Barcode_sum

    print(total_cost_sum)
    # print(lengths)
    
    
def Task2():

    Barcode = Barcode_list.replace("\n", "")

    Barcode_instr = [(idx, c) for idx, c in enumerate(Barcode) if c != "?"]

    for test_length in range(6, len(Barcode) + 1):
        
        Positions_in_test_length = [(idx % test_length, instr) for (idx, instr) in Barcode_instr]
        
        if has_conflict(Positions_in_test_length):
            continue
        
        Barcode_sum = test_length                
        break
    print(Barcode_sum)
    
Task2()