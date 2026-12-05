import pandas as pd

books = [
    "1984",
    "Лісова пісня",
    "Кайдашева сім'я",
    "Гаррі Поттер і філософський камінь",
    "Володар перснів"
]

authors = [
    "Джордж Оруелл",
    "Леся Українка",
    "Іван Нечуй-Левицький",
    "Дж. К. Роулінг",
    "Дж. Р. Р. Толкін"
]

year_of_publish = [1949,
        1911,
        1879,
        1997,
        1954
]

genres = ["Антиутопія",
          "Драма",
          "Реалізм",
          "Фентезі",
          "Фентезі"
]

data = {
    "Book name": books,
    "Author": authors,
    "Year of publish": year_of_publish,
    "Genres": genres,
}

df = pd.DataFrame(data)
df.index += 1

print(df)