from itertools import product

# returs a set of button combinations. uses the cartesian product of all given elements in the list with a given repeat lenght. 
# (repeat signifies how many elements are in each combination, e.g. if repeat = 3, then each combination will have 3 elements)
def button_combos(iterables, reps):
    return list(set(product(iterables, repeat = reps)))

# Assumes button is a string, number is an int and button consists of digits.
def push_button(button, number):

    # replaces all instances of a with b
    if "->" in button:
        a, b = button.split("->")
        return int(str(number).replace(a, b))

    if number != 0:
        # appends the button to the number
        if button.isdigit(): 
            return int(str(number) + button)
        # multiplies the given number by the button
        if button.startswith('*'):
            return number * int(button[1:])
        # // is floor division, rounds down to nearest integer
        if button.startswith('/'):
            return number // int(button[1:])
        # converts the number (base 10) to octal representation (base 8) (could also use format(number, 'o')
        if button == "oct":
            return int(oct(number)[2:])
        # // floor division, since numbers are base 10, removing the last digit is equivalent to floor dividing by 10.
        if button == "bksp":
            return number // 10

    if number == 0:
        # replaces the number with the button
        if button.isdigit():
            return int(button)
        else:
            return 0


number_of_presses = 3        
buttons = []
set_of_numbers = set()


with open('D5/D5 input.txt', 'r') as file:
    line = file.read().split()
    buttons = [button.strip("[]") for button in line]

    
for i in range(2, number_of_presses + 1):
    #make a list of all i length combos of buttons presses
    combos = button_combos(buttons, i)
    print(combos)
    #for each combo, push buttons in order and add the final number to the total
    for combo in combos:
  
        previous = 0
        print(combo)
        for button in combo:
            number = 0
            print(button)
            print(previous)
            number = push_button(button, previous)
            previous = number
            print(number)
        #append only unique numbers to the set    
        set_of_numbers.add(previous)

total = sum(set_of_numbers)  

print(total)



# starts at 0
# combinations of (at most 3) button presses.
# 0 = no buttons pressed 

# pressing [A] appends the A. If it's 0, it changes it to [A], [A][A]. Example: pressing [5] on 12 = 125
# 0 pressing [*A] multiplies the displayed value by A. Multiplying 0 gives 0. Example: pressing [*11] on 123 = 1353
# 0 pressing [/A] divides the displayed value by A, rounding down. Dividing 0 gives 0. Example: pressing [/7] on 118 = 16, pressing again would give 2. 
# pressing [A->B] replaces all instances of A with B. Pressing [0->8] on 0 would give 8. Example: pressing [1->8] on 101 would give 808.
# 0 pressing [oct] repplaces value with digits of its octal representation (base 8). Example: pressing [oct] on 123 = 173, doing it again would change it to 255.
# 0 pressing [bksp] removes rightmost digit of value (if value is a single digit then it turns to 0). Example: pressing [bksp] on 26 = 2, pressing again would give 0.

# single button pressed 