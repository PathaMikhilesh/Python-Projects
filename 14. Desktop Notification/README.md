
# 🔔 Desktop Notification System

A simple Python-based Desktop Notification System that allows users to create and send custom desktop notifications multiple times. Users can customize notification titles, messages, display duration, repeat count, and delay between notifications.

## 📌 Features

- **Custom Notification Title:** Enter your own notification title.
- **Custom Notification Message:** Display any message you want.
- **Custom Notification Icon:** Uses a custom `.ico` image.
- **Notification Duration:** Set the notification display duration.
- **Repeat Notifications:** Send the same notification multiple times.
- **Custom Delay:** Set the time interval between repeated notifications.
- **Multiple Notifications:** Send different notifications without restarting the program.
- **Exit Option:** Stop the program whenever required.

## 🛠️ Technologies Used

- Python
- Plyer
- Time Module
- Pillow (for icon conversion, if used)

## 📂 Project Structure

```text
14. Desktop Notification/
│
├── Icon.ico
├── Icon.png
├── Icon_Conversion.py
├── main.py
└── README.md
```

## ⚙️ Installation

**1. Install Python**

Make sure Python is installed on your system.

**2. Install Required Library**

Open the terminal and execute:

```bash
python -m pip install plyer
```

**3. Run the Project**

Navigate to the project directory and execute:

```bash
python main.py
```

## ▶️ How It Works

1. Run the Python program.
2. Enter the notification title.
3. Enter the notification message.
4. Specify the notification duration.
5. Enter how many times the notification should repeat.
6. Set the delay between notifications.
7. The program displays the notifications on your desktop.
8. Choose whether to send another notification or exit.

## 🖼️ Project Assets

- `Icon.ico` – Custom icon used for desktop notifications.
- `Icon.png` – Original PNG image.
- `Icon_Conversion.py` – Python script used to convert the PNG image into ICO format.

## ⚠️ Note

The `timeout` parameter requests a notification display duration, but actual banner dismissal is controlled by Windows notification settings.

## 👨‍💻 Author

**Mikhilesh Patha**

- LinkedIn: [Mikhilesh Patha](https://www.linkedin.com/in/mikhileshpatha/)
- GitHub: [PathaMikhilesh](https://github.com/PathaMikhilesh)

---

⭐ If you find this project useful, consider giving the repository a star!
