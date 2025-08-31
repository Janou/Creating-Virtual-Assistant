import speech_recognition as aa
import pyttsx3
import pywhatkit
import datetime
import wikipedia

listener = aa.Recognizer()
# Improve recognition settings
listener.energy_threshold = 4000  # Adjust based on your environment
listener.dynamic_energy_threshold = True
listener.pause_threshold = 0.8
listener.phrase_threshold = 0.3

machine = pyttsx3.init()
    
def talk(text):
    machine.say(text)
    machine.runAndWait()
    
def input_instruction():
    max_attempts = 2
    for attempt in range(max_attempts):
        try:
            with aa.Microphone() as origin:
                if attempt == 0:
                    print("listening ...")
                else:
                    print("listening again ...")
                    
                # Adjust for ambient noise on first attempt
                if attempt == 0:
                    listener.adjust_for_ambient_noise(origin, duration=0.5)
                
                speech = listener.listen(origin, timeout=3, phrase_time_limit=6)
                print("Processing speech...")
                
                # Try Google first
                instruction = listener.recognize_google(speech, language='en-US')
                instruction = instruction.lower().strip()
                
                if "janou" in instruction:
                    instruction = instruction.replace("janou", "").strip()
                
                print(f"Command received: '{instruction}'")
                return instruction
            
        except aa.UnknownValueError:
            if attempt == max_attempts - 1:
                print("Could not understand audio after multiple attempts")
            continue
            
        except aa.RequestError as e:
            print(f"Speech recognition error: {e}")
            return ""
            
        except aa.WaitTimeoutError:
            if attempt == max_attempts - 1:
                print("No speech detected - timeout")
            continue
    
    return ""

def play_janou():
    
    instruction = input_instruction()
    
    # Check if instruction is empty or None
    if not instruction:
        talk("Sorry, I didn't catch that. Please try again.")
        return True
        
    print(f"Received command: '{instruction}'")
    print("Processing command...")
    
    if "play" in instruction:
        song = instruction.replace("play", "").strip()
        talk("playing " + song)
        pywhatkit.playonyt(song)
        
    elif "time" in instruction:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        print(f"Current time: {current_time}")
        talk("Current time is " + current_time)
        
    elif "date" in instruction:
        current_date = datetime.datetime.now().strftime("%d/%m/%Y")
        print(f"Current date: {current_date}")
        talk("Today's date is " + current_date)
        
    elif "how are you" in instruction:
        print("Responding to: how are you")
        talk("I am fine, how about you?")
        
    elif "what is your name" in instruction or "your name" in instruction:
        print("Responding to: name question")
        talk("I am janou, your personal assistant. What can I do for you?")

    elif "who is" in instruction:
        person = instruction.replace("who is", "").strip()
        print(f"Looking up information about: {person}")
        try:
            info = wikipedia.summary(person, 1)
            print(info)
            talk(info)
        except:
            talk("Sorry, I couldn't find information about that person.")
            
    elif "stop" in instruction or "quit" in instruction or "exit" in instruction:
        talk("Goodbye!")
        return False
        
    else:
        print(f"Command '{instruction}' not recognized")
        talk("I didn't understand that command. Try saying play, time, date, how are you, what is your name, or who is.")
        
    print("Command completed. Waiting for next command...")
    return True

# Main loop to keep janou running
talk("Hello! I am janou, your personal assistant. How can I help you?")
while True:
    if not play_janou():
        break