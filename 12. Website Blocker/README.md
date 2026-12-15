
# 🌐 Website Blocker Using Python

## 📌 Project Overview

A Python-based Website Blocker that allows users to block selected websites automatically for a specified period of time.

The user can enter website names along with the blocking start date, start time, end date, and end time. The program automatically blocks and unblocks the websites according to the given schedule by modifying the Windows Hosts file.

## ✨ Features

- Accepts multiple website names from the user.
- Supports comma-separated website inputs.
- Automatically handles `www` and non-`www` versions.
- Allows users to specify blocking start date and time.
- Allows users to specify blocking end date and time.
- Automatically blocks websites at the scheduled time.
- Automatically unblocks websites after the scheduled period.
- Preserves existing Hosts file entries outside its managed section.
- Validates the blocking start and end times.
- Uses Python's built-in modules.

## 🛠️ Technologies Used

- Python 3
- datetime Module
- time Module
- Windows Hosts File

## 📋 Requirements

- Python 3.x
- Windows Operating System
- Administrator privileges

## 📦 Installation

**1. Clone the repository**

```bash
git clone https://github.com/PathaMikhilesh/Python-Projects.git
```

**2. Navigate to the project directory**

```bash
cd "Python-Projects/11. Website Blocker"
```

**3. No external Python libraries are required.**

## ▶️ How to Run

1. Open PowerShell or Command Prompt as Administrator.
2. Navigate to the project directory.
3. Execute the following command:

```bash
python website_blocker.py
```

4. Enter the website names separated by commas.
5. Enter the blocking start date and time.
6. Enter the blocking end date and time.

## 💻 Sample Input

```text
Enter websites separated by commas: www.youtube.com, www.instagram.com, www.facebook.com

Enter start date and time (DD-MM-YYYY HH:MM): 16-12-2026 09:00

Enter end date and time (DD-MM-YYYY HH:MM): 16-12-2026 17:00
```

### Expected Output

```text
Websites to block: ['www.youtube.com', 'youtube.com', 'www.instagram.com', 'instagram.com', 'www.facebook.com', 'facebook.com']

Blocking starts: 2026-12-16 09:00:00

Blocking ends: 2026-12-16 17:00:00

Waiting for blocking time...

Started blocking the list of websites.

Website blocking stopped.

```

*Note: The blocking and unblocking messages appear at their respective scheduled times.*

## ⚙️ Working Process

1. The program accepts website names from the user.
2. It processes the website names and adds both `www` and non-`www` versions.
3. It accepts the blocking start and end date/time.
4. It continuously checks the current date and time.
5. When the scheduled start time is reached, the selected websites are added to the Windows Hosts file.
6. The websites are redirected to the localhost IP address (`127.0.0.1`).
7. When the scheduled end time is reached, the program removes its managed entries from the Hosts file.
8. The selected websites become accessible again, subject to other network or browser restrictions.

## ⚠️ Warning

- This program modifies the Windows Hosts file (`C:\Windows\System32\drivers\etc\hosts`).
- Run the Python script with **Administrator privileges**.
- Keep the program running until the scheduled blocking end time.
- The computer must remain powered on throughout the scheduled period.
- Do not manually modify or delete the Website Blocker entries while the program is running.
- Incorrect modifications to the Hosts file may affect website accessibility.
- Make a backup of the original Hosts file before running the program.
- Some websites may require additional subdomain entries to be blocked.
- This project is intended for educational purposes. Use it responsibly.

## 📁 Project Structure

```text
11. Website Blocker/
│
├── website_blocker.py
└── README.md
```

## 👨‍💻 Author

**Mikhilesh Patha**

- GitHub: [PathaMikhilesh](https://github.com/PathaMikhilesh)

---

⭐ If you find this project useful, consider giving the repository a star!
