while True:
    x=input("/nEnter Your Value (or Type EXIT to end the program):")

    if x.lower() == "exit":
        print("Program ended.")
        break

    if x.isdigit():
        x = int(x)
    elif x.replace('.','',1).isdigit():
        x = float(x)
    elif x.lower() == "true" or x.lower() == "false":
        x = bool(x)
    elif x.lower() == "none":
        x = None
    elif x.startswith("[") and x.endswith("]"):
        x = eval(x)  #list
    elif x.startswith("(") and x.endswith(")"):
        x = eval(x)  #tuple
    elif x.startswith("{") and x.endswith("}"):
        x = eval(x)

    print("/n Detected Data Type :")
    print("int:",type(x) == int)
    print("float:", type(x) == float)
    print("bool:", type(x) == bool)
    print("string:", type(x) == str)
    print("list:", type(x) == list)
    print("set:", type(x) == set)
    print("dictionary:", type(x) == dict)
    print("tuple", type(x) == tuple)
    print("NoneType:",type(x) == type(None))


