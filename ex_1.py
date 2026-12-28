'''Exercise 1 — Find all matching positions
Write a function named find_all(items, target).

Input:
- Items: ["login", "error", "login"]
- Target: "login"
Expected output: [0, 2]
'''

def find_all(items, target):

    # initialize a list to store the result
    result = []

    # iterate through items
    for i, item in enumerate(items):
        if item == target:
            result.append(i)

    return result

# Verify multiple matching positions.
assert find_all(
    ["login", "error", "login"],
    "login"
) == [0, 2]

# Verify empty input.
assert find_all([], "login") == []

# Display the result.
print(find_all(["login", "error", "login"], "login"))
