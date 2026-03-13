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

#Test code
# TEST: Send a message to the logger's input pipe
logger_proc.stdin.write("START I wanna be a real boy\n")
logger_proc.stdin.flush()