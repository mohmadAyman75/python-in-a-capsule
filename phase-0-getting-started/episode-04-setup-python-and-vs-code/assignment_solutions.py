"""Python in a Capsule - Assignment 0: GETTING STARTED
Solutions for the 10 mini projects.
Run the file and choose a project number."""

# ============================================================
# Project 01 - Hello, me
# ============================================================
def project_01():
    print("Sara")
    print("Tanta")
    print("I want to build apps")


# ============================================================
# Project 02 - Quick math
# ============================================================
def project_02():
    print(60 * 3)
    print(250 - 45)
    print((45 + 60) / 2)


# ============================================================
# Project 03 - Text or number?
# ============================================================
def project_03():
    print("7 + 3")
    print(7 + 3)


# ============================================================
# Project 04 - Binary peek
# ============================================================
def project_04():
    print(bin(5))
    print(bin(8))
    print(bin(255))


# ============================================================
# Project 05 - Letter codes
# ============================================================
def project_05():
    print(ord("A"))
    print(ord("a"))
    print(ord("Z"))


# ============================================================
# Project 06 - My PC specs card
# ============================================================
def project_06():
    print("--------------------")
    print("CPU:     Intel i5")
    print("Cores:   4")
    print("RAM:     8 GB")
    print("Storage: 256 GB SSD")
    print("--------------------")


# ============================================================
# Project 07 - RAM vs storage
# ============================================================
def project_07():
    print("RAM: fast")
    print("RAM: small")
    print("RAM: lost at power off")
    print()
    print("Storage: slower")
    print("Storage: big")
    print("Storage: keeps data")
    print()
    print("Variables live in RAM")


# ============================================================
# Project 08 - Fix the bugs
# ============================================================
def project_08():
    # Print("Hi")    -> NameError (capital P)
    print("Hi")
    # print("Menu"   -> SyntaxError (missing ))
    print("Menu")
    # print(Latte)    -> NameError (no quotes)
    print("Latte")


# ============================================================
# Project 09 - The café welcome screen
# ============================================================
def project_09():
    print("********************")
    print("   CAPSULE  CAFÉ")
    print("********************")
    print("Open: 8 AM - 12 AM")
    print("Latte: 60 EGP")
    print("Mocha: 65 EGP")
    print("Latte today:", 60 - 10, "EGP")
    print("See you soon!")


# ============================================================
# Project 10 - Explain it to your little brother
# ============================================================
def project_10():
    print("1. The game file is on the SSD")
    print("2. It is copied into RAM")
    print("3. The CPU runs it")
    print("4. You see it on the screen")
    print("Power off -> RAM is empty!")


if __name__ == "__main__":
    choice = input("Project number (1-10): ").strip().zfill(2)
    globals()[f"project_{choice}"]()
