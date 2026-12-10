class Student:
    def __init__(self, name, roll_number, grade):
        self.name = name
        self.roll_number = roll_number
        self.grade = grade

    @property
    def grade(self):
        return self.__grade

    @grade.setter
    def grade(self, value):
        value = value.strip().upper()
        
        if value not in ("A", "B", "C", "D", "E", "F"):
            raise ValueError("შეფასებად შეიყვანე ერთი ასო A-დან F-მდე.")
        self.__grade = value

    def __str__(self):
        return f"სახელი: {self.name} | სიის ნომერი: {self.roll_number} | შეფასება: {self.grade}"


def read_roll_number():
    try:
        number = int(input("სიის ნომერი: "))

    except ValueError:
        raise ValueError("სიის ნომერი უნდა იყოს მთელი რიცხვი.") from None
    
    if number < 1:
        raise ValueError("სიის ნომერი უნდა იყოს დადებითი.")
    return number


def find_student(students, number):
        for student in students:
            if student.roll_number == number:
                return student
        return None


def add_student(students):
    name = input("სტუდენტის სახელი: ").strip()

    if not name:
        raise ValueError("სახელი ცარიელია.")
    number = read_roll_number()

    if find_student(students, number) is not None:
        raise ValueError("ეს სიის ნომერი უკვე გამოყენებულია.")
    
    grade = input("შეფასება (A–F): ")

    students.append(Student(name, number, grade))

    print("სტუდენტი დაემატა.")


def main():
    students = []
    while True:
        print("\n1. ახალი სტუდენტის დამატება")
        print("2. ყველა სტუდენტის ნახვა")
        print("3. სტუდენტის ძებნა ნომრით")
        print("4. შეფასების განახლება")
        print("5. გასვლა")
        choice = input("აირჩიე მოქმედება: ").strip()

        try:
            if choice == "1":
                add_student(students)

            elif choice == "2":
                if not students:
                    print("სია ცარიელია.")
                for student in students:
                    print(student)

            elif choice in ("3", "4"):
                student = find_student(students, read_roll_number())
                if student is None:
                    print("ამ ნომრით სტუდენტი ვერ მოიძებნა.")
                elif choice == "3":
                    print(student)
                else:
                    student.grade = input("ახალი შეფასება (A–F): ")
                    print("შეფასება განახლდა.")

            elif choice == "5":
                break

            else:
                print("აირჩიე მენიუს ნომერი 1-დან 5-მდე.")

        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()