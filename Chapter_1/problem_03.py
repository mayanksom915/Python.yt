# 3. INSTALL AN EXTERNAL MODULE AND USE IT TO PERFORM AN OPERATION OF YOUR INTERESR.


import pyttsx3
engine = pyttsx3.init()

# For Mac, If you face error related to "pyobjc" when running the `init()` method :
# Install 9.0.1 version of pyobjc : "pip install pyobjc>=9.0.1"

engine.say("hey my name is mayank someone asked me to say this ")
engine.runAndWait()