
# Install required libraries:
# python -m pip install SpeechRecognition PyAudio pyjokes

import speech_recognition as sr
import datetime
import webbrowser
import pyjokes
import subprocess
import base64
import re




# GET AVAILABLE WINDOWS VOICES

def get_voices():

    script = """
    Add-Type -AssemblyName System.Speech
    $s = New-Object System.Speech.Synthesis.SpeechSynthesizer
    $s.GetInstalledVoices() | ForEach-Object {
        $_.VoiceInfo.Name
    }
    $s.Dispose()
    """

    result = subprocess.run(
        ["powershell.exe", "-NoProfile", "-Command", script],
        capture_output=True,
        text=True,
        encoding="utf-8"
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    return [
        voice.strip()
        for voice in result.stdout.splitlines()
        if voice.strip()
    ]
    
    
    

# TEXT TO SPEECH

selected_voice = None
assistant_name = None
assistant_gender = None
assistant_age = 10


def text_to_speech(text):

    print("\nAssistant:", text)

    try:

        text_encoded = base64.b64encode(
            text.encode("utf-8")
        ).decode("ascii")

        voice_encoded = base64.b64encode(
            selected_voice.encode("utf-8")
        ).decode("ascii")

        script = f"""
        Add-Type -AssemblyName System.Speech

        $text = [Text.Encoding]::UTF8.GetString(
            [Convert]::FromBase64String('{text_encoded}')
        )

        $voice = [Text.Encoding]::UTF8.GetString(
            [Convert]::FromBase64String('{voice_encoded}')
        )

        $speaker = New-Object System.Speech.Synthesis.SpeechSynthesizer

        $speaker.SelectVoice($voice)
        $speaker.Rate = 0
        $speaker.Volume = 100

        $speaker.Speak($text)

        $speaker.Dispose()
        """

        result = subprocess.run(
            ["powershell.exe", "-NoProfile", "-Command", script],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=60
        )

        if result.returncode != 0:
            print("Speech Error:", result.stderr)

    except Exception as e:
        print("Text-to-Speech Error:", e)




# SPEECH TO TEXT


recognizer = sr.Recognizer()
recognizer.pause_threshold = 0.8
recognizer.dynamic_energy_threshold = True


def speak_to_text():

    try:

        with sr.Microphone() as source:

            print("\nI Am Listening...")

            audio = recognizer.listen(
                source,
                timeout=8,
                phrase_time_limit=10
            )

        print("Recognizing...")

        data = recognizer.recognize_google(audio)

        print("You said:", data)

        return data.lower().strip()

    except sr.WaitTimeoutError:

        print("No speech detected.")
        return ""

    except sr.UnknownValueError:

        print("Sorry, I could not understand.")
        return ""

    except sr.RequestError:

        print("Speech recognition service unavailable.")
        return ""

    except Exception as e:

        print("Microphone Error:", e)
        return ""


# CURRENT TIME

def tell_time():

    now = datetime.datetime.now()

    current_time = now.strftime("%I:%M %p")

    print("\nCurrent Time:", current_time)

    hour = now.strftime("%I").lstrip("0") or "12"
    minute = now.minute
    period = now.strftime("%p")

    if minute == 0:
        spoken_time = f"{hour} {period}"

    elif minute < 10:
        spoken_time = f"{hour} oh {minute} {period}"

    else:
        spoken_time = f"{hour} {minute} {period}"

    text_to_speech(
        f"The current time is {spoken_time}."
    )




# CURRENT DATE

def tell_date():

    today = datetime.datetime.now()

    current_date = today.strftime("%A, %d %B %Y")

    print("\nToday's Date:", current_date)

    text_to_speech(
        f"Today's date is {current_date}."
    )




# OPEN WEBSITE

def open_website(command):

    website = re.sub(
        r"^(please\s+)?open\s+",
        "",
        command,
        flags=re.IGNORECASE
    ).strip()

    if not website:
        text_to_speech("Please tell me which website to open.")
        return

    website = website.replace(" ", "")

    if not website.startswith(("http://", "https://")):

        if "." not in website:
            website += ".com"

        website = "https://" + website

    print("\nOpening Website:", website)

    try:

        success = webbrowser.open(website)

        if success:
            text_to_speech("Opening your requested website.")

        else:
            text_to_speech("Unable to open the website.")

    except Exception as e:

        print("Website Error:", e)

        text_to_speech("Something went wrong while opening the website.")





# MAIN PROGRAM

if __name__ == "__main__":

    print("\n========== VOICE ASSISTANT ==========")

    # Get available Windows voices
    try:
        voices = get_voices()
        if not voices:
            raise RuntimeError("No Windows speech voices found.")
        print("\nAvailable Voices:\n")
        for index, voice in enumerate(voices):
            print(f"{index} = {voice}")
    except Exception as e:
        print("Unable to load Windows voices:", e)
        raise SystemExit

    # Select voice
    try:
        voice_choice = int(input("\nEnter your voice choice: "))
        if voice_choice < 0 or voice_choice >= len(voices):
            print("Invalid voice choice!")
            raise SystemExit
        selected_voice = voices[voice_choice]
    except ValueError:
        print("Please enter a valid number!")
        raise SystemExit
    print("\nSelected Voice:", selected_voice)
    

    # AUTOMATIC NAME AND GENDER SELECTION
    voice_lower = selected_voice.lower()
    if any(word in voice_lower for word in ["zira", "female", "woman", "hazel", "heera"]):
        assistant_gender = "female"
        assistant_name = "Sarah"
    else:
        assistant_gender = "male"
        assistant_name = "Peter"
    print("\nAssistant Name:", assistant_name)
    print("Assistant Gender:", assistant_gender.capitalize())
    print("Assistant Age:", assistant_age)


    # Test speech
    text_to_speech(
        f"Hello! My name is {assistant_name}. "
        f"I am your personal voice assistant. How can I help you?"
    )


    # MICROPHONE CALIBRATION
    try:
        with sr.Microphone() as source:
            print("\nCalibrating microphone...")
            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )
            print("Microphone ready!")
    except Exception as e:
        print("Microphone Error:", e)
        raise SystemExit

    # INFINITE LOOP
    while True:
        command = speak_to_text()
        if not command:
            continue
        command = re.sub(
            r"[^\w\s.]",
            "",
            command
        ).strip()
        
        
        
        # EXIT
        if command in [
            "exit",
            "quit",
            "stop",
            "goodbye",
            "exit assistant",
            "stop assistant",
            "close assistant"
        ]:
            text_to_speech(
                f"Goodbye! This is {assistant_name}. Have a nice day."
            )
            print("\n========== VOICE ASSISTANT STOPPED ==========")
            break


        # NAME
        elif "your name" in command or "who are you" in command:
            text_to_speech(
                f"My name is {assistant_name}."
            )


        # AGE
        elif "how old" in command or "your age" in command:
            text_to_speech(
                f"I am {assistant_age} years old."
            )

        # TIME
        elif any(word in command.split() for word in ["time", "clock"]):
            tell_time()


        # DATE
        elif "date" in command or "today" in command:
            tell_date()


        # JOKE
        elif "joke" in command:
            try:
                joke = pyjokes.get_joke(
                    language="en",
                    category="all"
                )
                print("\nJoke:", joke)
                text_to_speech(joke)
            except Exception as e:
                print("Joke Error:", e)
                text_to_speech(
                    "Sorry, I cannot get a joke right now."
                )



        # WEBSITE
        elif command.startswith("open "):
            open_website(command)



        # GREETING
        elif any(word in command.split() for word in ["hello", "hi", "hey"]):
            text_to_speech(
                f"Hello! I am {assistant_name}. How can I help you?"
            )

        # UNKNOWN COMMAND
        else:
            text_to_speech(
                "Sorry, I don't understand your command. Please try again."
            )
