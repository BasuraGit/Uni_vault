import numpy as np

with open("Day1_Input.txt", "r", encoding="utf-8") as file:
    Input = file.read()
    Ids = [int(Id) for Id in Input.split()]
    values, counts = np.unique(Ids, return_counts=True)
    Ids_uni = zip(values,counts)
    Ids_uni_sorted = sorted(Ids_uni, key=lambda tup : tup[1], reverse=True)
    
    # for ID in Ids_uni_sorted[:3]:
    #     print(ID)

    prod = 1
    for Id, count in Ids_uni_sorted[:3]:
        prod *= Id

    print(f"3 Most Common IDs multiplied: {prod}")
    
    prod = 1
    for Id, count in Ids_uni_sorted[-3:]:
        prod *= Id

    print(f"3 Least Common IDs multiplied: {prod}")
