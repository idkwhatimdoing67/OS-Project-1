3/13 6:33PM
Admittingly doing this devlog much later than I should have.  My apologies as I didn't review this part of the instructions before starting the code.  I started the project today as a result of my incredible procrastination so I can describe the sessions I've had and the thought process throughout building.

My original idea for building this, or strategy, would be to jot down notes and conceptual ideas from each file and then plug them into the code as comments. This would help me plan not just the code but also the research into what packages/syntax lookup I'd need for python

I'm coding this project in python mainly because it is my most used language but also because there is a lot of hidden functionality that I find useful (especially for a time-crunch like this is)

My general strategy beyond the planning phase would be to work up from logger (the easiest looking file), to encryption, then finally to driver.  Ideally I'd be able to pull code from the prior file which has worked out at least from building Logger to Encryption with some of the beginning code.

I'll jot down some of my thoughts from commit history (which will be a better detail of my process most likely)

Logger I wanted to start with testing write functionality.  My original idea was to write directly but a detail came up in reviewing syntax for python that I'd need to "append" the document instead.

I also had a small error, as I usually code in colab and not VScode, when running the code I just ran straight from the terminal which gave me a sys.argv[1] error.  This was resolved with me just writing a proper command prompt "python3 Logger.py testlog.txt"

That prompt fix also allowed me to drop the original text file I added to the folder.

Another interesting thing came up when looking into syntax was that .flush() would be useful in ensuring that python didn't just keep write in limbo until a sufficient number of characters or text had been reached to push into the file.  Not entirely sure if that would've been an issue had I not included it but better safe than sorry.

Logger beyond some of the initial tests for functionality was fine, I made some small adjustments after building that were noted in the commit history

Encryption began with me able to pull initial code from Logger after this I wanted to create a structure to fill in for the objectives I had:
Pass
Encrypt
Decrypt

I found building the skelaton for this and tee-ing myself up to be effective in letting me focus on specific tasks rather than trying to visualize the entire portion of pass or encryption from scratch

After writing functionality for pass I found that I'd need to simplify the Encrypt and Decrypt process, rather than writing everything in the ELIF structure I got started on a cipher method to call from the structure instead.

Cipher was a process that I think python made quite easier than other languages (though I'm rusty with Java/C++ so maybe not) but having built in methods for ASCII conversion was cool

After cipher was built I just plugged it back into the ELIF structure and that was it.

Testing didn't destroy my PC so I was very relived there.

Driver is where I'm at as of writing this.  I got started there with setting up logger process as well as re-using the logfile input from Logger.  

My assumption, as it's been a while since I worked with processes, was that I'd break something so I wanted to write some testcode for the Logger_proc, after ensuring that it worked properly in appending text to the files, I got rid of it for the Encryption_proc and got started on the Menu

onlinegdb was nice for testing print statements as I didn't really want to run the entire code here for testing on simple things

I took a page from Encryption.py and built another ELIF structure for the commands so I could concentrate my attention one at a time.

Password was by far (as of now) the most irritating one to build.  I wrote the steps in what I wanted to do and built from those except forgot about the need for history list.

The logic for password and the logic for incorporating history list took probably the same amount of time but I was able to just append the user input as a listed option on the menu for history, the idea being that if there was no history that it'd be the only option.

It was, in retrospect good I had to go through this code again as I needed to add log entry code that I would've ignored the first time around plus correct RESULTS to RESULT.

I'm caught up now to the Encryption logic, great part about the Password logic was that I'm pretty sure I can just paste it word for word to Encrypt/Decrypt with minimal changes.  Might break something but we'll see shortly.

3/13 7:04PM
Sent Encrypt and Decrypt changes through to commit with typos corrected there,  looking at View History right now and scratching my head before realizing this is literally just needing to iterate through a list.

Overthinking the simple stuff is fun

3/13 7:12PM
Quit was an awesome thing to code (like 1 function)

Test error for driver, nothing functionally wrong yet but when encrypting
    "Select a number (0-0)" should be set to "Enter a new string to encrypt"
Need to recheck that from the paste

Ok so it wasn't a replacement it was an extra string output?  Either way needs correction
encryption worked though so I'm happy.

View history worked though returned string "Error from encryption: RESULT JYDFE" so seems to be the same here where we get functionality just some misplaced outputs

Note to self, don't forget to use stdin when calling writes unless you want an error

New test:
Error from encryption might actually be from lowercase input on encryption text, nope that's not it I get that error regardless.

That might be why there's no history though

Flush gave another issue, I was on a syntax role today then now I'm writing write.flush() instead of just flush() booooo


Test is complete and this one had some interesting errors, will stop to make a commit then come back here.

Encryption issues seem to stem from == 'RESULT', apparently .startswith() is a method
    This is exactly why I chose python by the way, these random methods are gold

New issue, fixed encryption however we don't see it in history
    the testlog updates however has 2026-03-13 19:28 [ENCRYPT] {msg} which I need to check (might be correct but I doubt it)

Also inf loop when I try to quit

Checked out encrypt and I need to actually write an append line when I try to save something to history (mind blowing)

New update, closing bug might actually be because I need to write .stdin.close() which sounds silly as well in retrospect

I got an error calling Quit\n (other bug I fixed, I used Quit before) i/o on closed file.  I think I might be entering twice when it's in process of closing

I was right, the process was actually closed I needed to add break statement and adding output for shutdown

Added a \n for view history so it seperates menu options

need to solve now the test log stuff, encrypt and decrypt won't send anything

Turns out testlog encryption issue came from forgetting f in f string

Need to copy adjustments made from encrypt to decrypt logic

Adjustment copied to decrypt, log msgs work just need to adjust log to take encrypted form

Ok perfect, that functionality looks good.  Might need to add a line that showcases new started history.

Changed some outputs from 0, to 0: 

3/13 8:03PM

Final test just went through successfully, I could cry.
But I won't.