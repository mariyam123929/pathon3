class Kniga:
    def __init__(self, nazvanie="", god_izdaniya=0, izdanie="", zhanr="", avtor="", tsena=0.0):
        self.nazvanie = nazvanie
        self.god_izdaniya = god_izdaniya
        self.izdanie = izdanie
        self.zhanr = zhanr
        self.avtor = avtor
        self.tsena = tsena

    def input(self, nazvanie=None, god_izdaniya=None, izdanie=None, zhanr=None, avtor=None, tsena=None):
        if nazvanie is None:
            self.nazvanie = input("Введите название книги: ")
            self.god_izdaniya = int(input("Введите год издания: "))
            self.izdanie = input("Введите издателя: ")
            self.zhanr = input("Введите жанр: ")
            self.avtor = input("Введите автора: ")
            self.tsena = float(input("Введите цену: "))
        else:
            self.nazvanie = nazvanie
            self.god_izdaniya = god_izdaniya
            self.izdanie = izdanie
            self.zhanr = zhanr
            self.avtor = avtor
            self.tsena = tsena

    def output(self):
        print("Информация о книге:")
        print("Название:", self.nazvanie)
        print("Год издания:", self.god_izdaniya)
        print("Издатель:", self.izdanie)
        print("Жанр:", self.zhanr)
        print("Автор:", self.avtor)
        print("Цена:", self.tsena, "руб.")
