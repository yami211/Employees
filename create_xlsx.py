
import pandas as pd
from datetime import date

try:
    df = pd.read_csv("employees.csv", encoding="utf-8")
except FileNotFoundError:
    print("Помилка: файл CSV не знайдено ❌")
    exit()

def get_age(birthdate):
    b = pd.to_datetime(birthdate).date()
    today = date.today()
    return today.year - b.year - ((today.month, today.day) < (b.month, b.day))

df["Вік"] = df["Дата народження"].apply(get_age)

try:
    with pd.ExcelWriter("employees.xlsx") as writer:
        df.to_excel(writer, sheet_name="all", index=False)
        df[df["Вік"] < 18].to_excel(writer, sheet_name="younger_18", index=False)
        df[(df["Вік"] >= 18) & (df["Вік"] <= 45)].to_excel(writer, sheet_name="18-45", index=False)
        df[(df["Вік"] > 45) & (df["Вік"] <= 70)].to_excel(writer, sheet_name="45-70", index=False)
        df[df["Вік"] > 70].to_excel(writer, sheet_name="older_70", index=False)
    print("Ok  XLSX файл створено успішно.")
except Exception as e:
    print("Помилка при створенні XLSX файлу ")
    print(e)