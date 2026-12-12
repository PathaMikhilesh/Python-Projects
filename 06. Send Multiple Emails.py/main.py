import smtplib as sl

obj=sl.SMTP('smtp.gmail.com', 587)  # 587 is the port number for TLS
obj.ehlo()  # Identify ourselves to the SMTP server
obj.starttls()  # Start TLS encryption
obj.ehlo()  # Identify ourselves again after starting TLS

obj.login('your_email@gmail.com', 'your_password')
# replace your_email@gmail.com and your_password with your actual Gmail credentials

subject = 'Test Email from Python Script '
body = 'This is a test email sent from a Python script using smtplib.'
message="subject: {}\n\n{}".format(subject, body)

listaddress=['recipient1@gmail.com', 
             'recipient2@gmail.com',
             'recipient3@gmail.com']
# You can add more email addresses to the list as needed
# replace the email addresses in the list with the actual recipients' email addresses


obj.sendmail('your_email@gmail.com', listaddress, message)  # Send the email to all recipients in the list
print('Email sent successfully!')

obj.quit()  # Close the connection to the SMTP server