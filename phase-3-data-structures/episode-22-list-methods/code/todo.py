tasks = []
while True:
    cmd = input("add / done / show / quit: ").strip()
    if cmd == "add":
        tasks.append(input("  task: "))
    elif cmd == "done":
        t = input("  which task? ")
        if t in tasks:
            tasks.remove(t)
    elif cmd == "show":
        for t in tasks:
            print("  -", t)
    elif cmd == "quit":
        break
