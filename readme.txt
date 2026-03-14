
How to actually run, open terminal and type: python3 Driver.py testlog.txt
For the final arg, testlog.txt can be any textfile name, I include in submission "newtestlog.txt"
This has a copy of my final test and if you'd like can be used instead to include your test too or simply review

When running:
You'll find a menu that requires numerical input, to incorporate the history selection you will need to type 0 for new selections or
if this is your first selection:

IE: setting password for the first time will give one option, 0: Enter new password
The same principle applies with encrypt

Logger.py:
This file is responsible for providing the log info to whichever log.txt you intialize

Encryption.py
This file is responsible for encrypting/decrypting strings provided

Driver.py:
This file is the actual code that provides the menu and makes use of these other files.

devlog.md:
This file houses my log, it was written late into development (mistake on my part I forgot about it until recently)
Though as I began development today, the thoughts I wrote in there are fresh, I did my best to jot down notes on development up until I caught up with myself
Notes in current development include some details on bugs and how I fixed them.


Notes:
I did my best, along with frequent commit notes, to comment as many lines as possible
This was both for my thought process in building and also to showcase that process.

You may find ''' ''' comment chunks in certain areas where I try to create a check list for myself.
    These might not be accurate to the current build as they were beginning processes that I was forced to adjust
    On a surface level these shouldn't be too different though
    # comments should be accurate though
