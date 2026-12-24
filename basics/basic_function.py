def outer_function(x):
    def inner_function():
        print(f"x from outer function: {x}")

    inner_function()


outer_function(40)


# when modifying variables to be global use the global keyword
