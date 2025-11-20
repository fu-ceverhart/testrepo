list_of_ints = [1, 2, 3, 4, 5, 6]

def sum_of_evens(provided_list):
    sum = 0
    for num in provided_list:
        if num % 2 == 0: sum += num
    return sum

# print(sum_of_evens(list_of_ints))

# first = input("Enter a string: ")
# second = input("Enter another string: ")

def compare_strings(string1, string2):
    if string1 == string2:
        return True
    else:
        return False


# print(compare_strings(first, second))

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height


    def area(self):
        return self.width * self.height
    

    def perimeter(self):
        return 2 * (self.width + self.height)
    

# rect = Rectangle(5, 10)
# print("Area:", rect.area())
# print("Perimeter:", rect.perimeter())

def return_vowels(input_string):
    vowels = "aeiouAEIOU"
    return [char for char in input_string if char in vowels]


# user_input = input("Enter a string: ")
# print("Vowels in the string:", return_vowels(user_input))

list1 = [1, 2, 3]
list2 = ["a", "b", "c"]

def combine_lists(list1, list2):
    return list1 + list2

print(combine_lists(list1, list2))