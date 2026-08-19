# 1.  PRINT A POEM :-

print('''Twinkle twinkle little star.
How I wonder what you are.
Up above the world so high.
Like a diamond in the sky.
Twinkle twinkle little star.
How I wonder what you are.

Twinkle twinkle little star.
How I wonder what you are.
Up above the world so high.
Like a diamond in the sky.
Twinkle twinkle little star.
How I wonder what you are.''')


# 2.  USE REPL AND PRINT THE TABLE OF 5 USING IT :-


# C:\Users\Mayank>python
# Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
# Type "help", "copyright", "credits" or "license" for more information.
# >>> 5*1
# 5
# >>> 5*2
# 10
# >>> 5*3
# 15
# >>> 5*4
# 20
# >>> 5*5
# 25
# >>> 5*6
# 30
# >>> 5*7
# 35
# >>> 5*8
# 40
# >>> 5*9
# 45
# >>> 5*10
# 50
# >>>


# 3. INSTALL AN EXTERNAL MODULE AND USE IT TO PERFORM AN OPERATION OF YOUR INTERESR :-


import pyttsx3
engine = pyttsx3.init()

engine.say("hey my name is mayank someone asked me to say this ")
engine.runAndWait()


#4. Write a python program to print the contents of a directory using the os module, 
#Search online for the function which does that :-

import os

# Specify the directory path
directory = "/"

# Get the list of files and directories
contents = os.listdir(directory)

# Print each item
print("Contents of the directory:")
for item in contents:
    print(item)