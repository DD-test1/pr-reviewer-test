def find_duplicates(items):
    """
    Returns a set of duplicate items from the given list.
    Example:
    >>> find_duplicates([1, 2, 2, 3, 1])
    {1, 2}
    """
    seen = set()
    duplicates = []  # ❌ should be a set to avoid duplicates in output
    for item in items:
        if item in seen:
            duplicates.append(item)  # ❌ list append allows multiple repeats
        else:
            seen.add(item)
    return duplicates  # ❌ returns list instead of set

if __name__ == "__main__":
    data = ["apple", "banana", "apple", "orange", "banana", "grape"]
    print("Input:", data)
    print("Duplicates:", find_duplicates(data))  # Output will have repeated duplicates
