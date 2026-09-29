def divide(bill, people):
    try:
        each = bill / people
    except ZeroDivisionError:
        print("  can't split between 0 people")
    else:
        print(f"  each pays {each:.2f}")
    finally:
        print("  done")

divide(300, 4)
divide(300, 0)
