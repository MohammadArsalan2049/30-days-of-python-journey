

A = 'thirty '
B = 'Days '
C = 'Of '
D = 'python'

concatenate_string = A + B + C + D
print(concatenate_string)

A1 = 'coding '
B1 = 'for'
C1 = ' all'
concatenate_string1 = A1 + B1 + C1
print(concatenate_string1)

company = 'Coding For All'
print(company)

print(len(company))

print(company.upper())

print(company.lower())

print(company.capitalize())

print(company.title())

print(company.swapcase())

print(company.find('Coding'))
print(company.index('Coding'))

print(company.replace('Coding', 'Python'))

print(company.replace('All', 'Everyone'))

print(company.split())

string1 = 'Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon'
print(string1.split(','))

print(company[0])
print(company[10])
print(company[-1])

print(company.index('C'))
print(company.index('F'))

print(company.rindex('l'))

print('you can not end a sentence with because because because is a conjunction'.index('because'))

print('you can not end a sentence with because because because is a conjunction'.rindex('because'))

print('you can not end a sentence with because because because is a conjunction'.find('because'))

print(company.startswith('Coding'))
print(company.endswith('Coding'))

print('   Coding For All      '.strip())

print('30daysofpython'.isidentifier())
print('thirty_days_of_python'.isidentifier())

string2 = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print('-'.join(string2))

print('I am enjoying this challenge.\nI just wonder what is next.')

print('Name\t\tAge\tCountry\tCity\nAsabeneh\t250\tFinland\tHelsinki')

print('The radius of a circle is 10 meters.\nThe area of the circle is 314.1592653589793 meters square.')

print('8 + 6 = 14\n8 - 6 = 2\n8 * 6 = 48\n8 / 6 = 1.3333333333333333\n8 % 6 = 2\n8 // 6 = 1\n8 ** 6 = 262144')

print(company[6:])

string_new = 'you can not end a sentence with because because because is a conjunction'
print(string_new[31:54])

print(''.join(word[0] for word in 'Python For Everyone'.split()))
print(''.join(word[0] for word in company.split()))  # CFA
sentence = 'You cannot end a sentence with because because because is a conjunction'
start = sentence.index('because')
print(sentence[start:start + len('because because because')])