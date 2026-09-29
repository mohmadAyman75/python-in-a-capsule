def countdown(n):
    if n == 0:              # base case
        print("Open!")
        return
    print(n)
    countdown(n - 1)        # smaller problem

countdown(3)
