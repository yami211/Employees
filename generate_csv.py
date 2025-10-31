
import csv
import random
from faker import Faker

fake = Faker('uk_UA')

male_patr = ["Іванович", "Петрович", "Сергійович", "Олександрович", "Миколайович", "Володимирович", "Андрійович", "Юрійович", "Богданович", "Дмитрович", "Олегович", "Васильович", "Романович", "Степанович", "Михайлович", "Григорович", "Вікторович", "Артурович", "Євгенович", "Ігорович"]
female_patr = ["Іванівна", "Петрівна", "Сергіївна", "Олександрівна", "Миколаївна", "Володимирівна", "Андріївна", "Юріївна", "Богданівна", "Дмитрівна", "Олегівна", "Василівна", "Романівна", "Степанівна", "Михайлівна", "Григорівна", "Вікторівна", "Артурівна", "Євгенівна", "Ігорівна"]

num_records = 500
male_count = int(num_records * 0.6)
female_count = num_records - male_count

employees = []

for _ in range(male_count):
    employees.append([
        fake.last_name_male(),
        fake.first_name_male(),
        random.choice(male_patr),
        "Чоловіча",
        fake.date_of_birth(minimum_age=17, maximum_age=87)
    ])

for _ in range(female_count):
    employees.append([
        fake.last_name_female(),
        fake.first_name_female(),
        random.choice(female_patr),
        "Жіноча",
        fake.date_of_birth(minimum_age=17, maximum_age=87)
    ])

random.shuffle(employees)

with open("employees.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Прізвище", "Ім’я", "По батькові", "Стать", "Дата народження"])
    writer.writerows(employees)

print("CSV файл успішно створено ")