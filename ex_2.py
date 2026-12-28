'''
Exercise 2 — Count document frequency
Today, our project counts every word occurrence.

Document frequency is different: it counts the number of documents containing a word, regardless of how frequently that word appears inside each document.

Input:
- Document 1: ["login", "error", "login"]
- Document 2: ["error", "slow"]
Expected output:
Word	Document frequency
login	1
error	2
slow	1

'''
def document_frequency(documents):

    #create a empty dict 
    result = {}

    # Iterate through the documents and capture unique words
    for i in documents:
        for j in set(i):
            result[j] = result.get(j,0) + 1

    return result

    
# Define two tokenized documents.
documents = [
    ["login", "error", "login"],
    ["error", "slow"]
]

# Verify document frequency instead of raw term frequency.
assert document_frequency(documents) == {
    "login": 1,
    "error": 2,
    "slow": 1
}

# Verify input containing empty documents.
assert document_frequency([[], []]) == {}


print(document_frequency(documents))

