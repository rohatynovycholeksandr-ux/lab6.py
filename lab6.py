import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

# ЧАСТИНА 1. ГЕНЕРАЦІЯ ДАНИХ

np.random.seed(6)

n = 500

age = np.random.randint(18, 81, n)
gender = np.random.choice(['Male', 'Female'], n)

blood_pressure = np.clip(
    100 + age * 0.5 + np.random.normal(0, 10, n), 80, 200
).round(1)

cholesterol = np.clip(
    140 + age * 0.7 + np.random.normal(0, 20, n), 100, 350
).round(1)

df = pd.DataFrame({
    'age': age,
    'gender': gender,
    'blood_pressure': blood_pressure,
    'cholesterol': cholesterol
})

folder = os.path.dirname(os.path.abspath(__file__))

csv_path = os.path.join(folder, 'variant_06.csv')
df.to_csv(csv_path, index=False)

print("Дані збережено у variant_06.csv")


# ЧАСТИНА 2. АНАЛІЗ ДАНИХ

df = pd.read_csv(csv_path)

df['age_group'] = pd.cut(
    df['age'],
    bins=[17, 35, 55, 80],
    labels=['18-35', '36-55', '56-80']
)

# Середній тиск та холестерин
grouped = df.groupby(
    ['age_group', 'gender'], observed=True
)[['blood_pressure', 'cholesterol']].mean()

print("\nСередні показники:")
print(grouped.round(2))

# Пацієнти з високими показниками
high_values = df[
    (df['blood_pressure'] > 140) |
    (df['cholesterol'] > 240)
]

print("\nКількість пацієнтів з високими показниками:")
print(len(high_values))

# Зведена таблиця
pivot = pd.pivot_table(
    df,
    index='age_group',
    columns='gender',
    values=['cholesterol', 'blood_pressure'],
    aggfunc='mean',
    observed=True
)

print("\nЗведена таблиця:")
print(pivot.round(2))


# ЧАСТИНА 3. ПОБУДОВА ДІАГРАМ

# Діаграма розсіювання
plt.figure(figsize=(8, 5))

plt.scatter(df['age'], df['cholesterol'], alpha=0.6)

plt.title('Залежність холестерину від віку')
plt.xlabel('Вік')
plt.ylabel('Рівень холестерину')
plt.grid()
plt.tight_layout()

scatter_path = os.path.join(folder, 'scatter.png')
plt.savefig(scatter_path)
plt.close()

# Діаграма Boxplot
plt.figure(figsize=(8, 5))

df.boxplot(column='blood_pressure', by='age_group')

plt.title('Розподіл тиску за віковими групами')
plt.suptitle('')
plt.xlabel('Вікова група')
plt.ylabel('Артеріальний тиск')
plt.grid()
plt.tight_layout()

boxplot_path = os.path.join(folder, 'boxplot.png')
plt.savefig(boxplot_path)
plt.close()

# Відкриття діаграм
print("\nДіаграми збережено!")

os.startfile(scatter_path)
os.startfile(boxplot_path)

print("Програму завершено успішно!")
