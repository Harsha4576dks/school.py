class School:
    def main(self):
        while True:
            student = input("enter the grade: ")

            # exit condition
            if student == "exit":
                print("good bye")
                break

            # check valid number
            if not student.isdigit():
                print("please enter a valid grade")
                continue

            # convert to integer
            student = int(student)

            # conditions
            if student > 8:
                print("highschool")

            elif student < 8:
                print("primaryschool")

            else:
                print("middle school")


s1 = School()
s1.main()