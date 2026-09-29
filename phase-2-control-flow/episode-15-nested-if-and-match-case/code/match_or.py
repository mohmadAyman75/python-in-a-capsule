answer = input("Continue? ").strip().lower()

match answer:
    case "y" | "yes":
        print("Let's go!")
    case "n" | "no" | "q":
        print("Bye!")
    case _:
        print("Please answer yes or no")
