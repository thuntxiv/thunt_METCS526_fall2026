# METCS 526 Fall 2026 - HOMEWORK 7
# Author: Tyler Hunt; Professor: Dr. David Mellor

import sys

#------------------------------PROBLEM 3: STABLE MATCHING----------------------------

def read_input(men:dict, women:dict):
    '''
    Reads a formatted file for n men and n women, populating the given dictionaries into
    nested dictionaries of the format {name:{name:rank (0...n-1)}}, representing each person's
    rankings of members of the opposite sex.

    PARAMETERS
        men:DICT
            An empty dictionary representing all the men and their preferences for each woman
        women:DICT
            An empty dictionary representing all of the women and their preferences for each man
    RETURN
        INT
            0 if the input file is valid, i.e.
                - the first non-blank line is the positive integer n (amount of men = amount of women)
                - the amount of men and women both equal n
                - No names are repeated within a person's ranking or when proposing a new ranking list
            -1 if the input file is invalid, i.e. it violates any of the above conditions
    '''

    n = input().strip()
    while n == "": # Keep looking for the first non-blank line of the input file. Must be a positive integer 'n'
        try:
            n = input().strip()
        except EOFError:
            print("Error: File is empty")
            return -1
    if not n.isnumeric():
        print("Error: First non-blank line is not a positive integer")
        return -1
    n = int(n)
    print("Input: ")
    for _ in range(n): # Read 'n' men
        try:
            line = input().strip()
            if line == "": continue # ignore blank lines
            print(line)
            line = line.split(" ")
            man = line.pop(0) # The man is the first name on the line

            # Check for duplicate women's names
            if len(line) != len(set(line)):
                print(f"Error: {man}'s list contains duplicates")
                return -1
            # Check the number of women in the man's ranking list
            if len(line) < n:
                print(f"Error: {man}'s list is too short (less than the number of women)")
                return -1
            if len(line) > n:
                print(f"Error: {man}'s list is too long (greater than the number of women)")
                return -1
            # Check if the man already appeared earlier, i.e. if he's a duplicate
            if man in men.keys():
                print(f"Error: {man} appears more than once")
                return -1
            # Create a dictionary of women's names to integer rankings (lower value = better)
            line = enumerate(line)
            ranks, names = zip(*line)
            rankings = dict(zip(names, ranks)) 
            men[man] = rankings # Make the dictionary accessible by the man's name
        except EOFError:
            break
    for _ in range(n):
        try:
            line = input().strip()
            if line == "": continue # ignore blank lines
            print(line)
            line = line.split(" ")
            woman = line.pop(0) # The woman is the first name on the line
            # Check for duplicate men's names
            if len(line) != len(set(line)):
                print(f"Error: {woman}'s list contains duplicates")
                return -1
            # Check the number of men in the woman's ranking list
            if len(line) < n:
                print(f"Error: {woman}'s list is too short (less than the number of men)")
                return -1
            if len(line) > n:
                print(f"Error: {woman}'s list is too long (greater than the number of men)")
                return -1
            # Check if the woman already appeared earlier
            if woman in women.keys():
                print(f"Error: {woman} appears more than once")
                return -1
            # Create a dictionary of men's names to integer rankings (lower value = better)
            line = enumerate(line)
            ranks, names = zip(*line)
            rankings = dict(zip(names, ranks))
            women[woman] = rankings # Make the dictionary accessible by the woman's name
        except EOFError:
            break
    try:
        # Check if there are still lines after processing 2n lines
        line = input().strip()
        if line != "":
            print("Error: Too many lines in input file")
            return -1
    except EOFError:
        pass
    # Check if the number of men equal the number of women
    if len(men.keys()) != len(women.keys()):
       print("Error: Number of men does not equal number of women") 
       return -1
    return 0

def make_matches(men:dict, women:dict):
    '''
    Uses stable matching to create the best possible pairings of men and women using a priority
    that prefers women's rankings to men's rankings, and compromises using the highest of both
    individuals' rankings when they cannot be assigned their preferred picks.
    
    PARAMETERS
        men:DICT<DICT>
            A nested dictionary of men's names to a dictionary of women's names to their integer rankings
            according to the given man's name
        women:DICT<DICT>
            A nested dictionary of women's names to a dictionary of men's names to their integer rankings
            according to the given woman's name
    RETURN
        DICT
            A dictionary of women:men representing the best possible pairings via stable matching
    '''
    men_left = list(men.keys()) # Using list.pop(0) to simulate a queue
    matches = dict() # Women:Men

    # Keep processing while there are still men in the queue
    while len(men_left) > 0:
        curr_man = men_left.pop(0)
        # Check each woman from most preferred to least preferred based on the current man's rankings
        for woman in men[curr_man]:
            # Case 1: Woman is already paired to a man; Check the woman's preferences
            if woman in matches.keys():
                matched_man = matches[woman]

                # If the woman prefers the current man more than the man she's already matched with,
                # put the matched man back into the queue and replace with the current man.
                # Otherwise, keep searching down the current man's rankings
                if women[woman][curr_man] < women[woman][matched_man]:
                    matches[woman] = curr_man
                    men_left.append(matched_man)
                    break
            # Case 2: Woman isn't matched yet; Assign pairing
            else:
                matches[woman] = curr_man
                break
    return matches

def main():
    '''
    Reads the input files and populates two dictionaries of men and women with their rankings of members of the
    opposite sex, then uses stable matching to create the best combination of pairings prioritizing the women's rankings and then
    the men's.
    '''
    # Nested dictionaries of name:{name:rank (0...n-1)} where lower values mean higher ranking
    men = dict()
    women = dict()
    if read_input(men, women) == 0:
        matches = make_matches(men, women)
        print("\nOutput: ")
        for woman, man in matches.items():
            print(man,woman)

if __name__ == "__main__":
    main()
    