class Avtomobil:
    def __init__(self, model="", god_vypuska=0, proizvoditel="", obem_dvigatelya=0.0, tsvet="", tsena=0.0):
        self.model = model
        self.god_vypuska = god_vypuska
        self.proizvoditel = proizvoditel
        self.obem_dvigatelya = obem_dvigatelya
        self.tsvet = tsvet
        self.tsena = tsena

    def input(self, model=None, god_vypuska=None, proizvoditel=None, obem_dvigatelya=None, tsvet=None, tsena=None):
        if model is None:
            self.model = input("Введите модель автомобиля: ")
            self.god_vypuska = int(input("Введите год выпуска: "))
            self.proizvoditel = input("Введите производителя: ")
            self.obem_dvigatelya = float(input("Введите объем двигателя (литры): "))
            self.tsvet = input("Введите цвет: ")
            self.tsena = float(input("Введите цену: "))
        else:
            self.model = model
            self.god_vypuska = god_vypuska
            self.proizvoditel = proizvoditel
            self.obem_dvigatelya = obem_dvigatelya
            self.tsvet = tsvet
            self.tsena = tsena

    def output(self):
        print("Информация об автомобиле:")
        print("Модель:", self.model)
        print("Год выпуска:", self.god_vypuska)
        print("Производитель:", self.proizvoditel)
        print("Объем двигателя:", self.obem_dvigatelya, "литров")
        print("Цвет:", self.tsvet)
        print("Цена:", self.tsena, "руб.")
