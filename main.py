import numpy as np

# 1. Придумываем жанры
genres = input("Введите жанры через пробел (например: ужасы драма комедия): ").split()
print(f"Оценивайте каждый жанр от 0 до 10 в таком порядке: {', '.join(genres)}\n")


# Функция спрашивает оценки, пока их не будет столько же, сколько жанров
def read_scores(who):
    while True:
        scores = input(f"Оценки ({who}): ").split()
        if len(scores) == len(genres):
            return np.array(list(map(int, scores)))
        print(f"Нужно ввести {len(genres)} оценки, попробуйте ещё раз")


# 2. Ваши оценки
me = read_scores("вы")

# 3. Друзья и их оценки
friends_count = int(input("\nСколько у вас друзей? "))
while friends_count < 1:
    friends_count = int(input("Нужен хотя бы один друг. Сколько у вас друзей? "))

results = []
for i in range(friends_count):
    name = input(f"\nИмя друга {i + 1}: ")
    scores = read_scores(name)
    distance = np.linalg.norm(me - scores)
    results.append((distance, name))

# 4. Сортируем: сначала самые близкие по вкусам
results.sort()

print("\nРейтинг друзей по схожести вкусов:")
for i in range(len(results)):
    distance, name = results[i]
    print(f"{i + 1}. {name} — расстояние {distance:.2f}")

best_name = results[0][1]
print(f"\nБольше всего ваши вкусы похожи с другом: {best_name}")
