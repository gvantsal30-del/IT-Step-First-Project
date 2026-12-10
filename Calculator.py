"""კონსოლური კალკულატორი ოთხი მოქმედებითა და გამოთვლების ისტორიით."""

from pathlib import Path #ისტორიის ფაილის მისამართთან მუშაობა.
class Operation:
    def __init__(self, first, second):
        self.first = first
        self.second = second

    def calculate(self):
        raise NotImplementedError("შვილმა კლასმა უნდა განსაზღვროს calculate() მეთოდი.")


# 2. თითოეული შვილი კლასი თავის არითმეტიკულ მოქმედებას ასრულებს.
class Addition(Operation):
    def calculate(self):
        return self.first + self.second


class Subtraction(Operation):
    def calculate(self):
        return self.first - self.second


class Multiplication(Operation):
    def calculate(self):
        return self.first * self.second


class Division(Operation):
    def calculate(self):
        if self.second == 0:
            raise ValueError("ნულზე გაყოფა შეუძლებელია.")
        return self.first / self.second


# 3. History კლასი მართავს გამოთვლების ისტორიის ფაილს.
class History:
    def __init__(self):
        # ისტორია შეინახება იმავე საქაღალდეში, სადაც calculator.py მდებარეობს.
        self.__path = Path(__file__).with_name("history.txt")

    def add(self, record):
        # "a" ქმნის ფაილს ან არსებულ ფაილში ჩანაწერს ბოლოში ამატებს.
        with self.__path.open("a", encoding="utf-8") as file:
            file.write(record + "\n")

    def show(self):
        if self.__path.exists():
            content = self.__path.read_text(encoding="utf-8").strip()
            if content:
                print(content)
                return

        print("ისტორია ცარიელია.")

    def remove_last(self):
        if self.__path.exists():
            # თითოეული ხაზი სიის ერთი ელემენტია.
            lines = self.__path.read_text(encoding="utf-8").splitlines()

            if lines:
                removed = lines.pop()

                # ბოლო ჩანაწერის ამოღების შემდეგ დარჩენილ ხაზებს უკან ვწერთ.
                with self.__path.open("w", encoding="utf-8") as file:
                    for line in lines:
                        file.write(line + "\n")

                print("ამოიშალა ბოლო ჩანაწერი:", removed)
                return

        print("ისტორია ცარიელია.")

    def delete_file(self):
        if self.__path.exists():
            self.__path.unlink()
            print("ისტორიის ფაილი წაიშალა.")
        else:
            print("ისტორიის ფაილი ჯერ არ არსებობს.")


# 4. თუ შეყვანილი ტექსტი რიცხვად ვერ გარდაიქმნა, მომხმარებელს ისევ ვეკითხებით.
def read_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("გთხოვ, შეიყვანე რიცხვი. მაგალითად, 5, -3 ან 2.5.")


# 5. ვკითხულობთ ორ რიცხვს, ვირჩევთ მოქმედებას და ვინახავთ შედეგს.
def run_calculation(history):
    first = read_number("შეიყვანე პირველი რიცხვი: ")
    second = read_number("შეიყვანე მეორე რიცხვი: ")

    operations = {
        "+": Addition,
        "-": Subtraction,
        "*": Multiplication,
        "/": Division,
    }

    while True:
        symbol = input("აირჩიე მოქმედება (+, -, *, /): ").strip()
        if symbol in operations:
            break
        print("ასეთი მოქმედება არ არსებობს. სცადე ხელახლა.")

    # მაგალითად, "/" ნიშნისთვის შეიქმნება Division(first, second).
    operation_class = operations[symbol]
    operation = operation_class(first, second)

    try:
        result = operation.calculate()
    except ValueError as error:
        print(error)
        return

    record = f"{first:g} {symbol} {second:g} = {result:g}"
    print(record)
    history.add(record)


# 6. მთავარი მენიუ ყოველი მოქმედების შემდეგ ხელახლა გამოჩნდება.
def main():
    history = History()

    while True:
        print("\n--- კალკულატორი ---")
        print("1. ახალი გამოთვლა")
        print("2. ისტორიის ნახვა")
        print("3. ბოლო ჩანაწერის ამოშლა")
        print("4. ისტორიის ფაილის წაშლა")
        print("0. გამოსვლა")

        choice = input("აირჩიე ნომერი: ").strip()

        try:
            if choice == "1":
                run_calculation(history)
            elif choice == "2":
                history.show()
            elif choice == "3":
                history.remove_last()
            elif choice == "4":
                history.delete_file()
            elif choice == "0":
                print("ნახვამდის!")
                break
            else:
                print("აირჩიე მენიუში მოცემული ნომერი.")
        except OSError:
            print("ისტორიის ფაილზე წვდომა ვერ მოხერხდა.")


# პროგრამის პირდაპირ გაშვებისას ვიძახებთ მთავარ მენიუს.
if __name__ == "__main__":
    main()