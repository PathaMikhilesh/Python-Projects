
email = input("Enter your Email : ")  # p@p.in, pm@gmail.com,....

if len(email) >= 6:
    if email[0].isalnum():
        if ("@" in email) and (email.count("@") == 1):
            if "." in email[email.index("@")+1:]:
                if " " not in email:
                    if email == email.lower():
                        if email[email.index("@")-1] != ".":
                            if email[email.index("@")+1] != ".":
                                if ".." not in email:
                                    if email[-1].isalpha():
                                        if email[email.index("@")+1:].count(".") >= 1:
                                            for i in email:
                                                if i.isspace():
                                                    print("Wrong Email! : Email must not contain space")
                                                    break
                                                elif i.isupper():
                                                    print("Wrong Email! : Email should not contain uppercase letters")
                                                    break
                                                elif i.isalpha() or i.isdigit():
                                                    continue
                                                elif i == "_" or i == "." or i == "@" or i == "-" or i == "+":
                                                    continue
                                                else:
                                                    print("Wrong Email! : Email must not contain special characters")
                                                    break
                                            else:
                                                print("Valid Email!")
                                        else:
                                            print("Wrong Email! : Domain must contain a dot")
                                    else:
                                        print("Wrong Email! : Email must end with an alphabet")
                                else:
                                    print("Wrong Email! : Email must not contain consecutive dots")
                            else:
                                print("Wrong Email! : Domain name must not start with a dot")
                        else:
                            print("Wrong Email! : Username must not end with a dot")
                    else:
                        print("Wrong Email! : Email should not contain uppercase letters")
                else:
                    print("Wrong Email! : Email must not contain space")
            else:
                print("Wrong Email! : Email must contain . in domain")
        else:
            print("Wrong Email! : Email must contain @ and only one @")
    else:
        print("Wrong Email! : Email must start with an alphabet or number")
else:
    print("Wrong Email! : Email must be at least 6 characters long")
