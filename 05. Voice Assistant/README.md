
# 🎙️ Voice Assistant Using Python

## 📌 Project Description

This project is a Python-based Voice Assistant that can listen to voice commands through a microphone, recognize speech, and respond using text-to-speech technology.

The assistant uses Windows built-in speech voices and allows users to select their preferred voice during startup. Based on the selected voice, the assistant automatically assigns a name and gender.

It can perform basic tasks such as telling the current time and date, opening websites, telling jokes, and responding to simple voice commands.

## ✨ Features

- **Voice Selection:** Choose from available Windows speech voices.
- **Male and Female Assistant:** Automatically assigns the assistant's name based on the selected voice.
- **Speech Recognition:** Converts spoken commands into text.
- **Text-to-Speech:** Responds verbally using the selected Windows voice.
- **Current Time:** Announces the current time.
- **Current Date:** Announces today's date.
- **Website Launcher:** Opens requested websites in the default browser.
- **Jokes:** Generates random jokes using the PyJokes library.
- **Voice Interaction:** Supports continuous voice commands.
- **Exit Command:** Stops the assistant when requested.

## 🛠️ Technologies Used

- Python
- SpeechRecognition
- PyAudio
- PyJokes
- Windows PowerShell
- System.Speech (Windows Text-to-Speech)
- Regular Expressions (`re`)
- Webbrowser Module
- Datetime Module
- Subprocess Module
- Base64 Module

## 📂 Project Structure

```text
5. Voice Assistant/
│
├── Voice_Assistant.py
└── README.md
```

## ⚙️ Requirements

- Python 3.x
- Windows Operating System
- Microphone
- Internet connection for Google Speech Recognition
- Installed Windows speech voices

## 📥 Installation

**1. Clone the repository**

```bash
git clone https://github.com/PathaMikhilesh/Python-Projects.git
```

**2. Navigate to the project directory**

```bash
cd Python-Projects/"5.Voice Assistant"
```

**3. Install the required libraries**

```bash
python -m pip install SpeechRecognition PyAudio pyjokes
```

## ▶️ How to Run

Execute the following command:

```bash
python Voice_Assistant.py
```

**1. Select your preferred voice** from the available Windows voices.

**2. Allow microphone access** when prompted.

**3. Start speaking** commands to interact with the assistant.

## 🗣️ Available Voice Commands

| Voice Command         | Action                     |
| --------------------- | -------------------------- |
| Hello / Hi / Hey      | Greets the user            |
| What is your name?    | Tells the assistant's name |
| How old are you?      | Tells the assistant's age  |
| What is the time?     | Announces the current time |
| What is today's date? | Announces today's date     |
| Tell me a joke        | Tells a random joke        |
| Open YouTube          | Opens YouTube              |
| Open Google           | Opens Google               |
| Exit / Stop / Goodbye | Terminates the assistant   |

## 🔄 How It Works

1. The program retrieves installed Windows speech voices.
2. The user selects a preferred voice.
3. The assistant automatically assigns its name and gender.
4. The microphone captures the user's voice.
5. SpeechRecognition converts the audio into text using Google Speech Recognition.
6. The program processes the recognized command.
7. The assistant performs the requested action.
8. System.Speech converts the response into spoken audio.

## ⚠️ Important Notes

- This project uses Windows PowerShell and `System.Speech`, so it is designed for Windows.
- Google Speech Recognition requires an active internet connection.
- Microphone access must be enabled.
- Available voices depend on the speech voices installed on your Windows system.
- The assistant uses predefined commands and does not currently support general AI conversations.

## 🚀 Future Improvements

- Add weather information.
- Add email functionality.
- Integrate an AI-powered conversational system.
- Add more voice commands.
- Improve natural language understanding.
- Add application launching functionality.

## 👨‍💻 Author

**Mikhilesh Patha**

- GitHub: [PathaMikhilesh](https://github.com/PathaMikhilesh)
- LinkedIn: [Mikhilesh Patha](https://www.linkedin.com/in/mikhileshpatha/)

---

⭐ If you find this project useful, consider giving the repository a star!
