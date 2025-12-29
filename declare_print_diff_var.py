"""Declare and print different types of variables and their types.
"""
def main():
    int_var = 42
    float_var = 4.15
    str_var = "Shyamala JK-Data Scientist"
    bool_var = True
    none_var = None
    list_var = [1, 2, 3]
    tuple_var = (1, 2, 3)
    dict_var = {"name": "Shyam", "role": "Data Scientist"}
    set_var = {1, 2, 3}
    complex_var = 1 + 2j
    bytes_var = b"Welcome"

    variables = [
        ("Integer", int_var),
        ("Float", float_var),
        ("String", str_var),
        ("Boolean", bool_var),
        ("None", none_var),
        ("List", list_var),
        ("Tuple", tuple_var),
        ("Dict", dict_var),
        ("Set", set_var),
        ("Complex", complex_var),
        ("Bytes", bytes_var),
    ]

    for name, value in variables:
        print(f"{name:8} -> {value!r}")


if __name__ == "__main__":
    main()




