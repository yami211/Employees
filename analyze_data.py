# analyze_data.py
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date

try:
    df = pd.read_csv("employees.csv", encoding="utf-8")
    print(" CSV файл відкрито успішно.")
except FileNotFoundError:
    print("Помилка: файл CSV не знайдено ❌")
    exit()

def get_age(birthdate):
    b = pd.to_datetime(birthdate).date()
    today = date.today()
    return today.year - b.year - ((today.month, today.day) < (b.month, b.day))

df["Вік"] = df["Дата народження"].apply(get_age)

gender_counts = df["Стать"].value_counts()
print("\nКількість за статтю:")
print(gender_counts)
gender_counts.plot(kind="bar", title="Кількість за статтю")
plt.show()

def get_category(age):
    if age < 18:
        return "younger_18"
    elif age <= 45:
        return "18-45"
    elif age <= 70:
        return "45-70"
    else:
        return "older_70"

df["Категорія"] = df["Вік"].apply(get_category)
cat_counts = df["Категорія"].value_counts().sort_index()
print("\nКількість за віковими категоріями:")
print(cat_counts)
cat_counts.plot(kind="bar", title="Кількість за віковими категоріями")
plt.show()

cat_gender = df.groupby(["Категорія", "Стать"]).size().unstack(fill_value=0)
print("\nКількість за статтю у кожній категорії:")
print(cat_gender)
cat_gender.plot(kind="bar", stacked=True, title="Стать у кожній віковій категорії")
plt.show()