
from time import *
import random as ran


def mistake(para_test, user_test):
    errors = 0
    for i in range(len(para_test)):
        try:
            if para_test[i] != user_test[i]:
                errors = errors + 1
        except:
            errors = errors + 1
    return errors + abs(len(para_test) - len(user_test))


def speed_time(time_start, time_end, user_input):
    time_difference = time_end - time_start
    if time_difference == 0:
        return 0
    time_minutes = time_difference / 60
    words = len(user_input.split())
    speed = words / time_minutes
    return round(speed)


while True:
    check = input("Ready to Test (yes/no) : ").lower()
    if check == "yes":
        test = [
            "Python is a high-level, interpreted, and easy-to-learn programming language created by Guido van Rossum and released in 1991. It is widely used in web development, data science, artificial intelligence, machine learning, automation, and software development. Python has a simple and readable syntax, which makes it beginner-friendly and popular among programmers. It supports object-oriented, procedural, and functional programming paradigms. Python also provides a large collection of built-in libraries and frameworks that help developers build applications quickly and efficiently. Due to its versatility and strong community support, Python has become one of the most popular programming languages in the world.",

            "Python is one of the most widely used programming languages because of its simplicity and versatility. It allows developers to write programs with fewer lines of code compared to many other languages. Python is used in various fields such as web development, data analysis, artificial intelligence, machine learning, and cybersecurity. Its easy-to-understand syntax makes it an excellent choice for beginners as well as experienced programmers.",

            "Python offers many powerful features that make programming efficient and productive. It is an interpreted language, which means code can be executed without compilation. Python supports object-oriented programming, dynamic typing, and automatic memory management. It also has a rich standard library that provides modules and functions for handling files, databases, networking, and many other tasks. These features help developers create robust applications quickly.",

            "Python is widely used in real-world applications across different industries. Companies use Python for developing websites, automating repetitive tasks, analyzing large datasets, and building machine learning models. Popular platforms such as YouTube, Instagram, and Spotify use Python in their technology stacks. Due to its extensive libraries and strong community support, Python continues to be a preferred language for innovation and software development."
        ]

        test1 = ran.choice(test)

        print("==========Typing Speed Analyzer==========")
        print(test1)
        print()

        initial_time = time()
        test_input = input("Enter : ")
        final_time = time()

        print("\n==========Test Results==========")
        print("Time Taken :", round(final_time - initial_time, 2), "Seconds")
        print("Speed :", speed_time(initial_time, final_time, test_input), "Words/Min")
        print("Errors :", mistake(test1, test_input))

    elif check == "no":
        print("Thank you")
        break
    else:
        print("Wrong input. Please enter yes or no.")
