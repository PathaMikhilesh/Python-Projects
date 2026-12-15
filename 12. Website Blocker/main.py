import datetime
import time


# Get website names from user
websites_to_block = input("Enter websites separated by commas: ").split(",")
list_of_sites_to_block = []

for website in websites_to_block:
    website = website.strip().lower()

    if website.startswith("https://"):
        website = website.replace("https://", "")
    elif website.startswith("http://"):
        website = website.replace("http://", "")

    website = website.split("/")[0]

    if website:
        list_of_sites_to_block.append(website)

        if not website.startswith("www."):
            list_of_sites_to_block.append("www." + website)


# Get start and end date/time
date_format = "%d-%m-%Y %H:%M"

start_time = datetime.datetime.strptime(
    input("Enter start date and time (DD-MM-YYYY HH:MM): "),date_format)

end_time = datetime.datetime.strptime(
    input("Enter end date and time (DD-MM-YYYY HH:MM): "),date_format)


# Hosts file configuration
# Path of the Windows hosts file
host_path = r"C:/Windows/System32/drivers/etc/hosts"   # replace \ with / in path configuration

# IP address used to redirect website requests to localhost
redirect = "127.0.0.1"

start_marker = "# WEBSITE BLOCKER START"
end_marker = "# WEBSITE BLOCKER END"


if end_time <= start_time:
    print("End time must be greater than start time.")

else:

    print("\nWebsites to block:", list_of_sites_to_block)
    print("Blocking starts:", start_time)
    print("Blocking ends:", end_time)

    print("\nWaiting for blocking time...")

    blocking_active = False

    while True:

        current_time = datetime.datetime.now()
        

        # Start blocking websites
        if start_time <= current_time < end_time and not blocking_active:
            with open(host_path, "r+") as host_file:
                content = host_file.readlines()
                host_file.seek(0)
                for line in content:
                    if line.strip() not in [start_marker, end_marker]:
                        host_file.write(line)
                host_file.write(start_marker + "\n")
                for site in list_of_sites_to_block:
                    host_file.write(redirect + " " + site + "\n")
                host_file.write(end_marker + "\n")
                host_file.truncate()
            blocking_active = True
            print("\nStarted blocking the list of websites.")



        # Stop blocking websites
        elif current_time >= end_time:
            if blocking_active:
                with open(host_path, "r") as host_file:
                    content = host_file.readlines()
                with open(host_path, "w") as host_file:
                    inside_block = False
                    for line in content:
                        if line.strip() == start_marker:
                            inside_block = True
                        elif line.strip() == end_marker:
                            inside_block = False
                        elif not inside_block:
                            host_file.write(line)
                blocking_active = False
                print("\nWebsite blocking stopped.")
            break
        time.sleep(5)
