
from plyer import notification
import time

if __name__ == "__main__":

    while True:
        title = input("\nEnter the notification title: ")
        message = input("Enter the notification message: ")
        timeout = int(input("Enter notification duration (seconds): "))
        repeat = int(input("How many times should the notification repeat? "))
        delay = int(input("Enter delay between notifications (seconds): "))

        for i in range(repeat):
            notification.notify(
                title=title,
                message=message,
                app_icon=r"C:/Users/PATHA MIKHILESH/Desktop/Proc/Python/14. Desktop Notification/Icon.ico",
                timeout=timeout
            )

            print(f"Notification {i + 1}/{repeat} sent!")

            if i < repeat - 1:
                time.sleep(delay)

        choice = input("\nDo you want to send another notification? (yes/no): ").lower()

        if choice != "yes":
            print("Notification program stopped!")
            break
