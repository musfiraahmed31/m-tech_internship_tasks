text = input("Enter a string: ")
if len(text) > 0:
    print("First character:", text[0])
    print("Last character:", text[-1])
    print("Length:", len(text))
    print("Uppercase:", text.upper())
else:
    print("Empty string!")
