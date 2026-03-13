#Logger.py
#This will be the logger file for the project.

'''
Input will be a string of text
	First word of that string will be the action
	Rest of string is message
Output to file will be [Time] [“Action word”] “Message”
If action word = “QUIT” then end program

Note: Will manually provide log file and have logger make adjustments
rather than create new ones constantly

'''

import sys #Need for log file argument
import datetime #Need for datetime requirement

#Need to first test file input
#Ensure test input:
#python3 logger.py mytestlog.txt

# logfilename takes on first argument
log_filename = sys.argv[1]

# While the log file is open we use "a" to append and not rewrite the log file
'''
Need to read words into the write rather than hard-writing a test

Two ways, commandline and pipes
'''

# Should check for when file opened
with open(log_filename, "a") as log_file:
    # Reviews commandline input
    for line in sys.stdin:
        cleanline = line.strip() #Cleans line first for \n

        # Loop checks if the cleaned line is QUIT command before breaking
        if cleanline == "QUIT":
            break

        # Split string into words by " " 1 time, should leave rest of message intact
        parts = cleanline.split(None, 1) #Adjusted to be None to account for any whitespace

        # Defines action and message as first and second parts of split
        action = parts[0]
        message = parts[1]

        # Get datetime
        now = datetime.datetime.now()
        timestamp = now.strftime("%Y-%m-%d %H:%M")

        # Need to write log entry with our pieces
        log_entry = f"{timestamp} [{action}] {message}\n"
        log_file.write(log_entry)

        # Extra line to ensure logfile correctly updated after new string writes
        log_file.flush()