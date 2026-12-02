numbers = []
counts = []

#Opening the file (WITH statement closes the file once done even during exceptions)

with open('D1/D1 input.txt', 'r') as file:
    """Expanded step-by-step. For each line in the file, checks if line.strip() = "" (empty evaluates to False)
     then ignores it, otherwise appends it to the list.
     - strip() removes invisible whitespaces (space, newline, tab)
     - int() converts to integer"""
    #for line in file:
    #    if line.strip():
    #        numbers.append(int(line.strip()))

    """List comprehension.
    # - int(line.strip()) is the value being automatically appended to list
    # - for line in file if line.strip() is the loop and condition (evaluates to false and doesn't get appended)"""
    #numbers = [int(line.strip()) for line in file if line.strip()]

    #Reads all lines and returns a list. Ignores empty lines, so there is no need for the previous IF statement.
    for line in file.readlines():
        numbers.append(int(line.strip()))

#Deduplicating the list of numbers. set() returns an unordered collection of elements.
unique = set(numbers)

#For each number in the unique set of numbers add the count and the number to a 2D array (list of lists).
for n in unique:
    counts.append([numbers.count(n), n])

#Sort the list in reverse (biggest to smallest)
counts.sort(reverse = True)

#Multiply the top 3 numbers whose count is the highest. 2nd element of each sublist within the list.
answer = counts[0][1] * counts[1][1] * counts[2][1]

print(answer)