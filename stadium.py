class Stadion:
    def __init__(self, nazvanie="", data_otkrytiya="", strana="", gorod="", vmestimost=0):
        self.nazvanie = nazvanie
        self.data_otkrytiya = data_otkrytiya
        self.strana = strana
        self.gorod = gorod
        self.vmestimost = vmestimost

    def input(self, nazvanie=None, data_otkrytiya=None, strana=None, gorod=None, vmestimost=None):
        if nazvanie is None:
            self.nazvanie = input("Введите название стадиона: ")
            self.data_otkrytiya = input("Введите дату открытия: ")
            self.strana = input("Введите страну: ")
            self.gorod = input("Введите город: ")
            self.vmestimost = int(input("Введите вместимость: "))
        else:
            self.nazvanie = nazvanie
            self.data_otkrytiya = data_otkrytiya
            self.strana = strana
            self.gorod = gorod
            self.vmestimost = vmestimost

    def output(self):
        print("Информация о стадионе:")
        print("Название:", self.nazvanie)
        print("Дата открытия:", self.data_otkrytiya)
        print("Страна:", self.strana)
        print("Город:", self.gorod)
        print("Вместимость:", self.vmestimost, "человек")
