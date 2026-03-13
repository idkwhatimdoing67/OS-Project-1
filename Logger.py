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

log_filename = sys.argv[1]

with open(log_filename, "a") as log_file:
    log_file.write("blahblahblah\n")
