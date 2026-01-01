def find_duplicates(lst):
    seen = set()
    duplicates = set()
    for num in lst:
        if num in seen:
            duplicates.add(num)
        seen.add(num)
    return list(duplicates)
numbers = [1, 2, 3, 2, 4, 5, 6, 5]
print("Duplicates:", find_duplicates(numbers))