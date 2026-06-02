# import itertools
# import string

# def generate_domains(prefix, suffix, number_length=2, letter_length=1):
#     numbers = [str(i).zfill(number_length) for i in range(10**number_length)]
#     letters = string.ascii_lowercase

#     for num in numbers:
#         for letter in letters:
#             yield f"{prefix}{num}{letter}{suffix}"

# # пример использования
# for domain in itertools.islice(
#         generate_domains("https://www.pinco", ".win"), 2600):
#     print(domain)

# https://mostbet-wtm5.cfd/

# import string
# import random

# def generate_random_domains(prefix, suffix, variable_length=3, count=46656):
#     chars = string.digits + string.ascii_lowercase

#     for _ in range(count):
#         random_part = ''.join(random.choices(chars, k=variable_length))
#         yield f"{prefix}{random_part}{suffix}"


# output_file = "cat-casinonew.txt"

# with open(output_file, "w", encoding="utf-8") as f:
#     for domain in generate_random_domains("https://cat-casino-", ".top/", variable_length=3, count=46656):
#         f.write(domain + "\n")

# print("Случайные домены сохранены.")

# import string
# import random

# def generate_random_domains(prefix, suffix, variable_length=4, count=1000):
#     letters = string.ascii_lowercase  # только a-z

#     for _ in range(count):
#         random_part = ''.join(random.choices(letters, k=variable_length))
#         yield f"{prefix}{random_part}{suffix}"


# output_file = "domainexpansion.txt"

# with open(output_file, "w", encoding="utf-8") as f:
#     for domain in generate_random_domains("https://1xbet-", ".top", variable_length=4, count=1000):
#         f.write(domain + "\n")

# print("Случайные домены сохранены.")






import itertools
import string

def generate_domains(prefix, suffix, number_length=2, letter_length=1):
    numbers = [str(i).zfill(number_length) for i in range(10**number_length)]
    letters = string.ascii_lowercase

    for num in numbers:
        for letter_combo in itertools.product(letters, repeat=letter_length):
            yield f"{prefix}{num}{''.join(letter_combo)}{suffix}"


def save_domains_to_file(filename, prefix, suffix, limit=None):
    with open(filename, "w", encoding="utf-8") as f:
        domains = generate_domains(prefix, suffix)
        
        if limit:
            domains = itertools.islice(domains, limit)
        
        for domain in domains:
            f.write(domain + "\n")


# # пример использования
save_domains_to_file(
    filename="pinco.txt",
    prefix="https://pinco",
    suffix=".win/ru",
    limit=6760
)

print("Домены сохранены в pinco.txt")

# import string
# import itertools

# prefix = "https://1xbet-"
# suffix = ".top"
# # chars = string.digits   # 0-9 + a-z
# chars = string.digits + string.ascii_lowercase
# output_file = "1xbet3.txt"

# with open(output_file, "w", encoding="utf-8") as f:
#     for combo in itertools.product(chars, repeat=3):
#         domain = prefix + ''.join(combo) + suffix
#         f.write(domain + "\n")

# print("Все уникальные домены (без дублей) сохранены.")