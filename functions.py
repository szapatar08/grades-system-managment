class qualifications:
    def average(n_grades):
        count = n_grades
        grades = 0
        while n_grades != 0:
            while True:
                input_grade = int(input("Enter a grade: "))
                if input_grade < 1 or input_grade > 5:
                    print("The grade has to be between 1 - 5\n")
                else:
                    break
            grades += input_grade
            n_grades -= 1
        return grades / count
    
    def not_reprove(average):
        if average > 3:
            return True
        else:
            print(f"The student reprove with {average} in average\n")
            return False
        
    def _pass(average):
        if average > 3 and average < 4:
            print(f"The student got a suficient average: {average}\n")
        elif average > 3 and average < 4:
            print(f"The student got a good average: {average}\n")
        else:
            print(f"The student got an excelent average: {average}\n")