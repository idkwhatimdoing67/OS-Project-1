#Driver.py
#This will be the driver program

'''
Driver:
Input: Name of log file from logger
After input, driver creates 2 processes
	1 process executes logger
	1 process executes encryption
Use pipes to communicate the files, python should have functionality to make this simple (yippee)
Output: Menu of commands
Note:
Each command must be logged
Result of each command must be logged
Start/exit should be logged
All strings should be encrypted and decrypted in a history that lasts for this run

'''

import sys
import subprocess #Need for process functionality

# Get logfile from input
log_file = sys.argv[1]

# Launch logger as process
logger_proc = subprocess.Popen(['python3','Logger.py', log_file], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

# Launch encryption as process
encryption_proc = subprocess.Popen(['python3','Encryption.py'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

# History list
history = []

# Start log session msg
logger_proc.stdin.write("START Driver_Started\n")

# Menu
while True:
    print("1. Set Password")
    print("2. Encrypt a String")
    print("3. Decrypt a String")
    print("4. View History")
    print("5. Quit")
        
    choice = input("\nSelect an option (1-5): ").strip()

    # if/else structure for menu, break placeholders
    if choice == '1':
        #Password

        '''
        Show history list with "New input" as an option
        Get input from user
        Send to encryption proc
        Take response from proc
        Output response
        '''
        # Show history list
        print("History Selection")
        for i, item in enumerate(history):
            print(f"{i}, {item}") #Should allow us to print history and the number of the item
        
        # Add input item to history list
        new_index = len(history)
        print(f"{new_index}: Enter new password")

        # Receive selection
        pass_choice = input(f"Select a number (0-{new_index}): ").strip()

        # History vs new
        if pass_choice.isdigit() and int(pass_choice) < len(history):
            pwd = history[int(pass_choice)]
        else:
            pwd = input("Enter password: ").strip().upper() # Input line, returns capital pass and strips extra space
        
        # Send to encryption proc
        encryption_proc.stdin.write(f"PASS {pwd}\n")
        encryption_proc.stdin.flush() # Ensure immediate write

        # Take response from proc
        response = encryption_proc.stdout.readline().strip()

        # Check for response and output proper case
        if response == "RESULT":
            print ("Password set successfully")

            # Log entry/write insurance
            logger_proc.stdin.write("PASS Password changed\n")
            logger_proc.stdin.flush()
        else:
            print(f"Error from encryption: {response}")

    elif choice == '2':
        #Encrypt

        # Copied logic from pass for most of this

        # Show history list
        print("History Selection")
        for i, item in enumerate(history):
            print(f"{i}: {item}") #Should allow us to print history and the number of the item

        # Add input item to history list
        new_index = len(history)
        print(f"{new_index}: Enter new string to encrypt")

        # Receive selection
        msg_choice = input(f"Select a number (0-{new_index}): ").strip()

        # History vs new
        if msg_choice.isdigit() and int(msg_choice) < len(history):
            msg = history[int(msg_choice)]
        else:
            msg = input("Enter string: ").strip().upper() # Input line, returns capital pass and strips extra space
            # Save msg to history here
            if msg and msg not in history:
                history.append(msg)
        
        # Send to encryption proc
        encryption_proc.stdin.write(f"ENCRYPT {msg}\n")
        encryption_proc.stdin.flush() # Ensure immediate write

        # Take response from proc
        response = encryption_proc.stdout.readline().strip()

        # Check for response and output proper case
        if response.startswith("RESULT"):
            encrypted_val = response.split(None, 1)[1] #Need to drop RESULT part of output string
            print (f"Encrypted Result: {encrypted_val}")

            # Log entry/write insurance
            logger_proc.stdin.write(f"ENCRYPT {encrypted_val}\n")
            logger_proc.stdin.flush()
        else:
            print(f"Error from encryption: {response}")
    elif choice == '3':
        #Decrypt

        # Show history list
        print("History Selection")
        for i, item in enumerate(history):
            print(f"{i}: {item}") #Should allow us to print history and the number of the item

        # Add input item to history list
        new_index = len(history)
        print(f"{new_index}: Enter new string to decrypt")

        # Receive selection
        msg_choice = input(f"Select a number (0-{new_index}): ").strip()

        # History vs new
        if msg_choice.isdigit() and int(msg_choice) < len(history):
            msg = history[int(msg_choice)]
        else:
            msg = input("Enter string: ").strip().upper() # Input line, returns capital pass and strips extra space
            # Save msg to history here
            if msg and msg not in history:
                history.append(msg)
        
        # Send to encryption proc
        encryption_proc.stdin.write(f"DECRYPT {msg}\n")
        encryption_proc.stdin.flush() # Ensure immediate write

        # Take response from proc
        response = encryption_proc.stdout.readline().strip()

        # Check for response and output proper case
        if response.startswith("RESULT"):
            decrypted_val = response.split(None, 1)[1] #Need to drop RESULT part of output string
            print (f"Decrypted Result: {decrypted_val}")

            # Log entry/write insurance
            logger_proc.stdin.write(f"DECRYPT {decrypted_val}\n")
            logger_proc.stdin.flush()
        else:
            print(f"Error from decryption: {response}")
    elif choice == '4':
        #View History
        print("Current History:")

        if not history:
            print("[Empty]")
        else:
            for i, item in enumerate(history):
                print(f"{i}: {item}")
        
        print("\n")

    elif choice == '5':
        #Quit

        '''
        send quit message to both
        profit?
        '''

        # Quit msgs
        encryption_proc.stdin.write("QUIT\n")
        logger_proc.stdin.write("QUIT Driver_exit\n")

        # Anytime we write we flush, need to ensure consistency
        encryption_proc.stdin.flush()
        logger_proc.stdin.flush()

        encryption_proc.stdin.close()
        logger_proc.stdin.close()

        print("Shutdown success")
        break

        