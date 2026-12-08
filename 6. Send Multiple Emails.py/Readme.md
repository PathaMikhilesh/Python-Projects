
# 📧 Email Sending using Python (SMTP)

## 📌 Project Description

This project demonstrates how to send emails programmatically using Python's built-in `smtplib` library.

The program connects to Gmail's SMTP server, establishes a secure TLS connection, authenticates the sender using Gmail credentials (App Password), and sends an email to multiple recipients.

## 🚀 Features

- Connects to Gmail's SMTP server.
- Establishes a secure TLS connection.
- Authenticates using Gmail App Password.
- Sends emails to multiple recipients.
- Supports customizable email subjects and message bodies.

## 🛠️ Technologies Used

- **Python**
- **smtplib** – Establishes SMTP connections and sends emails.
- **Gmail SMTP Server** – Handles email delivery.

## 📦 Installation

No external libraries are required. The `smtplib` module is included in Python's standard library.

## ⚙️ Configuration

Before running the program:

1. Enable **2-Step Verification** in your Google Account.
2. Generate a Gmail **App Password**.
3. Replace the sender email address with your Gmail address.
4. Replace the password with your generated App Password.
5. Add the recipient email addresses to the `listaddress` list.

**Note:** Never share your App Password or upload it to GitHub.

## ▶️ How to Run

Run the Python file using:

```bash
python main.py
```

## 📤 Expected Output

```text
Email sent successfully!
```

## 📚 Concepts Covered

- SMTP (Simple Mail Transfer Protocol)
- Python `smtplib` module
- Gmail SMTP authentication
- TLS encryption
- Sending emails to multiple recipients
- Email subject and body formatting

## 🎯 Learning Outcome

Learned how to automate email sending using Python and Gmail's SMTP server, including secure authentication and sending emails to multiple recipients.

## 👨‍💻 Author

**Mikhilesh Patha**

GitHub: [PathaMikhilesh](https://github.com/PathaMikhilesh)
