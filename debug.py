
# TASK 2: THE EXPLANATION 
# 1. The Observation: At Index 1, the logic first skips a number. 
#    After removing '1' at Index 0, the number '3' shifts into Index 0. 
#    The loop moves to Index 1, jumping right over the '3'.
#
# 2. The Why: When you remove an item, the list shrinks and items shift left. 
#    The loop pointer moves forward to the next index. Since the data 
#    shifted backward, the pointer becomes "blind" to the element that 
#    just moved into the previous spot.

# TASK 1 & 3: THE FIXES

def clean_database_inplace(record_ids):
    for i in range(len(record_ids) - 1, -1, -1):
        if record_ids[i] % 2 != 0:
            record_ids.pop(i)
    return record_ids

def clean_database_new_list(record_ids):
    cleaned_data = []
    for record_id in record_ids:
        if record_id % 2 == 0:
            cleaned_data.append(record_id)
    return cleaned_data

# Testing the code
data = [1, 3, 4, 6, 7, 9, 10]
print(f"Fix 1 Result: {clean_database_inplace(data.copy())}")
print(f"Fix 2 Result: {clean_database_new_list(data)}")
