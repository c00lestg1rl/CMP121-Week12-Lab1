# Samantha Vasquez 
# CMP 131: Week 12, Lab 1 
# Assignment: String Manipulation 
# December 9, 2026

# Part 1: Create a Program Title 
print(f'~~~ STRING MANIPULATION PROGRAM ~~~')

# Part 2: Create the String Variable 
original_string = input('Enter a sentence or phrase: ')
if original_string.isalnum():
    print(f'You entered: {original_string}')
else:
    print(f'ERROR: Enter valid sentence or phrase')
    original_string= input('Enter new sentence or phrase: ')

# Part 3: Remove Unnecessary Spaces 
stripped_string= original_string.strip()
print(f'Original String: "{original_string}"')
print(f'Stripped String: "{stripped_string}"')

# Part 4: Display Basic String Information 
index = 0
while index < len(stripped_string):
    print(f'First Character: {stripped_string[0]}')
    print(f'Last Character: {stripped_string}')

# Part 5: Slice the String


# Part 6: Change the Letter Case


# Part 7: Replace Part of the String 


# Part 8: Split the String into Words 


# Part 9: Process the String with a Loop 


# Part 10: Organize the Program 