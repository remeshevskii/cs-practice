import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = 'lab11' / Path("charts")
charts.mkdir(exist_ok=True)


# Task 1


days = ['пн', 'вт', 'ср', 'чт', 'пт', 'сб', 'вс']
visitors = [42, 55, 61, 58, 76, 33, 18]

plt.figure(figsize=(8, 5))
plt.plot(days, visitors, marker='o', linestyle='-', color='b')
plt.title('Посещение библиотеки за день')
plt.xlabel('День недели')
plt.ylabel('Посетители, чел.')
plt.grid(True) 
plt.savefig(charts / '01_Library.png')
plt.close()


# Task 2


courses = ['Python', 'Английский', 'Дизайн', 'Робототехника']
students = [34, 21, 17, 28]

plt.figure(figsize=(8, 5))
bars = plt.bar(courses, students, color='skyblue')
plt.bar_label(bars)
plt.title('Запись на факултьтативы')
plt.xlabel('Факультатив')
plt.ylabel('Студенты')
plt.ylim(0, 40)
plt.savefig(charts / '02_courses.png')
plt.close()


# Task 3


travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])
plt.figure(figsize=(8, 5))
plt.hist(travel_minutes, bins=6, color='lightgreen', edgecolor='black')
plt.title('Время на дорогу до университета')
plt.xlabel('Время, мин.')
plt.ylabel('Число студентов')
plt.grid(axis='y')
plt.savefig(charts / '03_travel_time.png')
plt.close()


# Task 4


study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]
plt.figure(figsize=(8, 5))
plt.scatter(study_hours, test_score, s=70, alpha=0.7, color='coral')
plt.title('Подготовка и резултат теста')
plt.xlabel('подготовка, часы')
plt.ylabel('Баллы')
plt.savefig(charts / '04_study_score.png')


# Task 5


fig, axes = plt.subplots(1, 2, figsize=(8, 5))

axes[0].plot(days, visitors, marker='o', linestyle='-', color='b')
axes[0].set_title("Посещения библиотеки за неделю")
axes[0].set_xlabel("День недели")
axes[0].set_ylabel("Посетители, чел.")
axes[0].grid(True)

bars2 = axes[1].bar(courses, students, color='skyblue')
axes[1].bar_label(bars2)
axes[1].set_title("Запись на факультативы")
axes[1].set_xlabel("Факультатив")
axes[1].set_ylabel("Студенты, чел.")
axes[1].set_ylim(0, 40)

fig.suptitle("Данные студенческого кампуса")
plt.tight_layout() 
plt.savefig(charts / "05_two_panels.png")
plt.close()


# Task 6


with open('lab11/conclusions.txt', 'w', encoding='utf-8') as f:
    f.write("1. В пятницу библиотеку посетили чаще всего — 76 человек.\n")
    f.write("2. Самый популярный факультатив - Python, его выбрали 34 студента.\n")
    f.write("3. Большинство студентов добираются до университета за 15-25 минут.\n")
    f.write("4. Прослеживается зависимость: чем больше часов подготовки, тем выше баллы.\n")

print("Все графики успешно сохранены в папку 'charts', файл conclusions.txt создан.")