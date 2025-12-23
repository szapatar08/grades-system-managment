import functions

while True:
    try:
        system = int(input("1 - Averages\n2 - Quit\nWhat do you want to do? "))
        if system < 1 or system > 2:
            print("Enter a valid value\n")
        else:
            if system == 1:
                while True:
                    n_grades = int(input("How many grades do you want to average? "))
                    if n_grades < 0:
                        print("Enter a valid value\n")
                    else:
                        break
                average = functions.qualifications.average(n_grades)
                not_reprove = functions.qualifications.not_reprove(average)
                if not_reprove:
                    functions.qualifications._pass(average)
            else:
                break
    except:
        print("Enter a valid value\n")