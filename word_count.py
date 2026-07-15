countries = ["United States", "Canada", "Mexico", "Brazil", "Argentina", "United Kingdom", "France", "Germany", "Italy", "Spain", "China", "Japan", "India", "Australia", "South Africa"]
first_letter = input("Enter the first letter of the country: ")
count = 0
output = []
for country in countries:
    # if country[0] == 'S':
    if country.startswith(first_letter.upper()):
        count += 1
        output.append(country)
print(f"Number of countries starting with '{first_letter.upper()}': {count}")
print(f"the countries starting with '{first_letter.upper()}' are: {output}")