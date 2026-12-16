
# Shutdown App using Python

A simple Windows Shutdown Application developed using Python and Tkinter. This application provides a graphical user interface (GUI) to perform various system operations such as Restart, Scheduled Restart, Logout, Sleep, and Shutdown.

## Features

- **Restart:** Restarts the computer.
- **Restart Time:** Restarts the computer after 20 seconds.
- **Log-Out:** Logs out the current Windows user.
- **Sleep:** Puts the computer into sleep mode.
- **Shutdown:** Shuts down the computer.

## Technologies Used

- Python
- Tkinter
- OS Module
- Windows Command Line

## Project Structure

```text
13. Shutdown App/
│
├── main.py
└── README.md
```

## Understanding Windows Shutdown Commands

Python's `os.system()` function allows us to execute Windows command-line instructions directly from Python.

### 1. Restart Command

```python
os.system("shutdown /r /t 1")
```

- `shutdown` – Windows command used to control system power operations.
- `/r` – Restarts the computer.
- `/t` – Specifies the time delay before the operation.
- `1` – Delay of 1 second.

### 2. Restart After 20 Seconds

```python
os.system("shutdown /r /t 20")
```

- `/r` – Restarts the computer.
- `/t` – Specifies the delay in seconds.
- `20` – Restarts after 20 seconds.

### 3. Logout Command

```python
os.system("shutdown /l")
```

- `/l` – Logs off the current user.
- No timer is supported with `/l`.

### 4. Sleep Command

```python
os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
```

This command uses the Windows Power Profile functionality through `rundll32.exe` to request a sleep-state transition.

**Note:** Its behaviour depends on Windows power settings and hibernation configuration.

### 5. Shutdown Command

```python
os.system("shutdown /s /t 1")
```

- `/s` – Shuts down the computer.
- `/t` – Specifies the delay in seconds.
- `1` – Shuts down after 1 second.

## Windows Shutdown Command Reference

| Command / Parameter | Meaning                               |
| ------------------- | ------------------------------------- |
| `shutdown`        | Windows shutdown utility              |
| `/r`              | Restart                               |
| `/s`              | Shutdown                              |
| `/l`              | Logout                                |
| `/t`              | Set time delay in seconds             |
| `1`               | 1-second delay                        |
| `20`              | 20-second delay                       |
| `/a`              | Abort a scheduled shutdown or restart |

### Cancel a Scheduled Shutdown

```python
os.system("shutdown /a")
```

This command cancels a pending shutdown or restart, provided it is still possible to abort it.

## How to Run the Project

**Step 1:** Install Python on your Windows computer.

**Step 2:** Clone the repository or download the project.

**Step 3:** Open the project folder in VS Code.

**Step 4:** Run the following command in the terminal:

```bash
python main.py
```

## Important Notes

- This project is designed for Windows operating systems.
- Save your work before testing Restart or Shutdown.
- The Sleep command may depend on Windows power settings.
- Administrator privileges may be required for certain system operations.
- Use the application carefully because these commands perform actual system operations.

## Learning Outcomes

Through this project, I learned:

- Python functions and modules.
- Tkinter GUI development.
- Button widgets and command callbacks.
- Python OS module.
- Executing Windows system commands.
- Basic GUI application development.

## Author

**Mikhilesh Patha**

- LinkedIn: [Mikhilesh Patha](https://www.linkedin.com/in/mikhileshpatha/)
- GitHub: [PathaMikhilesh](https://github.com/PathaMikhilesh)

---

⭐ If you find this project useful, feel free to explore my other Python projects!

**Developed with Python 🐍**
