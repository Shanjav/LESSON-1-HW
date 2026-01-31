class cat():
    def __init__(self, name, age, type):
        self.name = name
        self.age = age
        self.type = type
        self.intro = ""

    def showinfo(self):
        print("Details of the cat are:")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Type of cat:", self.type)

    def intro_cat(self):
        self.intro = input("Introduce The cat! :")
        print(self.intro)


c1 = cat("cookies", 2, "tabby cat")
c1.showinfo()
c1.intro_cat()