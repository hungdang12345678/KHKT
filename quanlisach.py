class Book :
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"{self.title} , {self.author} ({self.year})"
my_Book = Book("Dế mèn phiêu lưu ký", "Tô Hoài", 1942)
print(my_Book)
my_Book = Book("Đất rừng phương Nam", "Đoàn Giỏi", 1957)
print(my_Book)  