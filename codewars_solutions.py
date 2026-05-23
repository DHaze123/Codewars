
#even or odd
def even_or_odd(number):
    return "Even" if number % 2 == 0 else "Odd"


# Example usage
print(even_or_odd(2))   # Even
print(even_or_odd(7))   # Odd

#Convert number to string
def number_to_string(num):
    return str(num)


# Example usage
print(number_to_string(123))   # "123"
print(number_to_string(-100))  # "-100"

#remove spaces from strings
def remove_spaces(text):
    return text.replace(" ", "")


# Example usage
print(remove_spaces("Hello World"))     # "HelloWorld"
print(remove_spaces("Python is fun"))  # "Pythonisfun"

#vowelcount
def getCount(text):
    vowels = "aeiou"
    return sum(1 for char in text if char in vowels)


# Example usage
print(getCount("hello"))        # 2
print(getCount("programming"))  # 3
print(getCount("a e i o u"))    # 5