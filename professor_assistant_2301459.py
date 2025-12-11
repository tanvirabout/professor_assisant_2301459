import random

print("Welcome to professor assistant version 1.0.")

# Ask for professor name
name = input("Please Enter Your Name: ").strip()

print(f"Hello Professor {name}, I am here to help you create exams from a question bank.")

while True:
    choice = input(
        "Do you want me to help you create an exam (Yes to proceed | No to quit the program)? "
    ).strip().lower()

    if choice == "no":
        print(f"Thank you Professor {name}. Have a good day!")
        break

    elif choice == "yes":
        # Ask for question bank file path
        qbank_path = input("Please Enter the Path to the Question Bank: ").strip()

        try:
            with open(qbank_path, "r") as file:
                lines = file.readlines()

            # Validate Q/A pairs exist in proper format
            if len(lines) % 2 != 0:
                print("The question bank file format is invalid.")
                continue

            print("Yes, indeed the path you provided includes questions and answers.")

            # Store Q/A pairs in list
            questions = []
            for i in range(0, len(lines), 2):
                question = lines[i].strip()
                answer = lines[i + 1].strip()
                questions.append((question, answer))

            total_questions = len(questions)

            # Ask how many questions to use
            num = int(input(
                "How many question-answer pairs do you want to include in your exam? "
            ))

            if num > total_questions:
                print("Not enough questions in the question bank.")
                continue

            # Ask where to save exam
            output_file = input("Where do you want to save your exam? ").strip()

            # Randomly select Q/A pairs using randint
            selected = []
            while len(selected) < num:
                index = random.randint(0, total_questions - 1)
                if questions[index] not in selected:
                    selected.append(questions[index])

            # Write exam to output file
            with open(output_file, "w") as out:
                for i, (q, a) in enumerate(selected, 1):
                    out.write(f"Question {i}: {q}\n")
                    out.write(f"Answer {i}: {a}\n\n")

            print(
                f"Congratulations Professor {name}. "
                f"Your exam is created and saved in {output_file}."
            )

        except FileNotFoundError:
            print("The file path you provided does not exist.")
        except ValueError:
            print("Please enter a valid number.")

    else:
        print("Please answer with Yes or No.")
