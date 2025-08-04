# Number 1
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
zro_or_negative_numbers = [number for number in numbers if number < 0 or number == 0]
print(f"This is zero and negative numbers extracted : {zro_or_negative_numbers}")

# Number 2
list_of_lists = [[[1, 2, 3]], [[4, 5, 6]], [[7, 8, 9]]]
flaten_numbers = [number for sub_lst in list_of_lists for number in sub_lst[0]]
print(f"This is flatten numbers : {flaten_numbers}")

# Number 4
countries = [[("Finland", "Helsinki")], [("Sweden", "Stockholm")], [("Norway", "Oslo")]]
flatten_countries_list = [
    [country.upper(), country[:3].upper(), capital.upper()]
    for [[country, capital]] in countries
]
print(f"This is faltten countries : {flatten_countries_list} ")

# Number 5
countries = [[("Finland", "Helsinki")], [("Sweden", "Stockholm")], [("Norway", "Oslo")]]

to_dictionnaries = countries = [
    {"country": country.upper(), "city": city.upper()}
    for [[country, city]] in countries
]
print(f"This list todictionnaries : {to_dictionnaries}")
