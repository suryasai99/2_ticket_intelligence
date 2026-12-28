'''
Exercise 3 — Find the most frequent term
Input:
Word	Count
login	3
error	3
failed	2
payment	3

Create a function that returns the term with the largest count as a tuple.

If counts are tied, return the first term according to dictionary insertion order.

Expected result: ("login", 3).

If the dictionary is empty, return None.
'''

def largest_count(frequencies):

    # No best word has been identified yet.
    best_word = None
    best_count = None

    # Process each word and its frequency.
    for word, count in frequencies.items():
        if best_word is None or count > best_count:
            best_word = word
            best_count = count
    
    # Return None when the input dictionary is empty.
    if best_word is None:
        return None

    # Return the selected word and frequency as a tuple.
    return best_word, best_count


#frequencies = {}
frequencies = {
    "login": 3,
    "error": 3,
    "failed": 2,
    "payment": 3
}


print(largest_count(frequencies))

# python ex_3.py