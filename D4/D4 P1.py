
def solve_barcode_sequence(barcode):

    sequence_length = 1
    count = 0

    while count <= len(barcode):

        split = []
        sublist_verification = set()

        for i in range(sequence_length):
            #List comprehension: [list(barcode[i::n]) for i in range(sequence_length)]
            sublist = list(barcode[i::sequence_length])
            split.append(sublist)

        #print(split)
        for y, sequence_sublist in enumerate(split):
        #    print(sequence_sublist, y)
            characters = set()

            for char in sequence_sublist:
                if char != '?':
                    characters.add(char)

        #    print(characters)
            if len(characters) <= 1:
                sublist_verification.add('t')
            else:
                sublist_verification.add('f')

        #print(sublist_verification)
        #print(sequence_length)

        if 'f' not in sublist_verification:
            return sequence_length

        count += 1
        sequence_length += 1


barcodes = []
instructions = 0

with open('D4/D4 input.txt', 'r') as file:
    for line in file:
        if line.strip():
            barcodes.append(line.strip())           #list
            #barcodes.append(list(line.strip()))    #list of lists


for barcode in barcodes:

    min_sequence = solve_barcode_sequence(barcode)
    if min_sequence != None:
        instructions += min_sequence

print(instructions)



