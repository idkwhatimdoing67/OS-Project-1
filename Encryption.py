#Encryption.py
#This will be the encryption program

'''
Encryption:
Input will be string of text
	First word will be a command
	Rest of line will be arg for that command
	IE: “PRINT Hello John” would be like print(“Hello John”) conceptually
Output will be string
	First word is response type
	Rest of message is result of executed command

Note: Important to understand commands here
	Might see if there is a cypher package in python

'''

import sys # Need for stdin

passkey = None # Initializes passkey for command usage

# cipher method should handle encryption logic
# Inputs: text or argument, passkey, decryption flag (determine encrypt or decrypt)
def cipher(text, key, decrypt = False):
    result = "" #Intialize a result we're going to append

    for i in range(len(text)):
        # Use ord to convert char to ASCII
        char_val = ord(text[i]) - 65 #-65 removes uppercase value, treats chars like lowercase for simplicity

        # Get shift value
        key_char = key[i % len(key)]
        shift = ord(key_char) - 65

        # Apply to encryption
        if decrypt:
            new_val = (char_val - shift) % 26
        else:
            new_val = (char_val + shift) % 26
        
        result += new_val
    
    return result

# Borrowing this code from Logger
for line in sys.stdin:
    cleanline = line.strip() #Cleans line first for \n

    # Loop checks if the cleaned line is QUIT command before breaking
    if cleanline == "QUIT":
        break

    # Split string into words 1 time, should leave rest of message intact, use for all whitespace
    parts = cleanline.split(None, 1)

    # Defines command and argument as first and second parts of split
    command = parts[0]
    argument = parts[1]

    command = command.upper() # Should ensure uniformity with command inputs

    # Structure for checking command input

    # Pass command will take the argument as updated passkey and print result
    if command == "PASS":
        passkey = argument
        print("RESULT")
        sys.stdout.flush() #Make sure immediate write
    # 
    elif command == "ENCRYPT":
        break
    elif command == "DECRYPT":
        break

