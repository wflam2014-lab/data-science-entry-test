def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    if key in dct:
        print(f"Original value: {dct[key]}")
    
    dct[key] = value
    
    return dct


# Task 2
print(update_dictionary({}, "name", "Alice"))
print(update_dictionary({"age": 25}, "age", 26))

#CallOutputupdate_dictionary({}, "name", "Alice"){'name': 'Alice'} — key didn't exist, just added ✅update_dictionary({"age": 25}, 
# "age", 26)Prints Original value: 25, then returns {'age': 26} ✅
#Key concepts used:
#if key in dct — checks if the key already exists in the dictionary before updating
#dct[key] = value — works for both adding a new key and updating an existing one, so one line handles both cases neatly