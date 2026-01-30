import tkinter as tk
from tkinter import ttk, messagebox
import pygame

class Тамагочи:
    def __init__(self, root):
        self.root = root
        self.root.title("тамагочиииииии")
        self.root.geometry("400x600")

        self.деньги = 100
        self.вода = 80
        self.еда = 80
        self.энергия = 100
        self.сон = 100
        self.возраст = 0

        pygame.mixer.init()

        self.звук_пить = pygame.mixer.Sound('пить.mp3')
        self.звук_есть = pygame.mixer.Sound('еда.mp3')
        self.звук_спать = pygame.mixer.Sound('спать.mp3')
        self.звук_работы = pygame.mixer.Sound('работа.mp3')



        self.canvas = tk.Canvas(root, width=250, height=250)
        self.canvas.pack(pady=10)

        self.нормальное = None
        self.пьёт = None
        self.ест = None
        self.работает = None
        self.спит = None
        self.устал = None
        self.фотка = None

        #прогресс бары
        self.статусы = tk.Frame(root)
        self.статусы.pack(padx=10, pady=5)

        tk.Label(self.статусы, text="Вода").grid(row=0, column=0)
        self.вода_бар = ttk.Progressbar(self.статусы, length=80, orient="horizontal", maximum=100)
        self.вода_бар.grid(row=1, column=0, padx=5, pady=2)
        self.вода_бар['value'] = self.вода

        tk.Label(self.статусы, text="Еда").grid(row=0, column=1)
        self.еда_бар = ttk.Progressbar(self.статусы, length=80, orient="horizontal", maximum=100)
        self.еда_бар.grid(row=1, column=1, padx=5, pady=2)
        self.еда_бар['value'] = self.еда

        tk.Label(self.статусы, text="Энергия").grid(row=0, column=2)
        self.энергия_бар = ttk.Progressbar(self.статусы, length=80, orient="horizontal", maximum=100)
        self.энергия_бар.grid(row=1, column=2, padx=5, pady=2)
        self.энергия_бар['value'] = self.энергия

        tk.Label(self.статусы, text="Сон").grid(row=0, column=3)
        self.сон_бар = ttk.Progressbar(self.статусы, length=80, orient="horizontal", maximum=100)
        self.сон_бар.grid(row=1, column=3, padx=5, pady=2)
        self.сон_бар['value'] = self.сон

        self.деньги_лейбл = tk.Label(self.статусы, text=f"деньги{self.деньги}", width=10, bd=1)
        self.деньги_лейбл.grid(row=3, column=0)
        self.возраст_лейбл = tk.Label(self.статусы, text=f"возраст{self.возраст}", width=10, bd=1)
        self.возраст_лейбл.grid(row=3, column=1)

        self.кнопки = tk.Frame(root)
        self.кнопки.pack(pady=15)
        tk.Button(self.кнопки, text="пить", command=self.пить, width=12, height=2, bg="#FF5733").grid(row=0, column=0, padx=8, pady=5)
        tk.Button(self.кнопки, text="есть", command=self.есть, width=12, height=2, bg="#FFFF00").grid(row=0, column=1, padx=8, pady=5)
        tk.Button(self.кнопки, text="работать", command=self.работа, width=12, height=2, bg="#FFE4C4").grid(row=1, column=0, padx=8, pady=5)
        tk.Button(self.кнопки, text="спать", command=self.спать, width=12, height=2, bg="#76EEC6").grid(row=1, column=1, padx=8, pady=5)

        #начинаю запускать код
        self.начать_старение()
        self.загрузить_изображения()

    def загрузить_изображения(self):

        self.нормальное = tk.PhotoImage(file="тамагочи.png")
        self.пьёт = tk.PhotoImage(file="пить.png")
        self.ест = tk.PhotoImage(file="еда.png")
        self.работает = tk.PhotoImage(file="работа.png")
        self.спит = tk.PhotoImage(file="спит.png")
        self.устал = tk.PhotoImage(file="грусть.png")

        self.показать_фото(self.нормальное)
    def показать_фото(self, img):
        if img is None:
            return
        if self.фотка is None:
            self.фотка = self.canvas.create_image(125, 125, image=img)
        else:
            self.canvas.itemconfig(self.фотка, image=img)

    def показать_действие(self, действие_img, длительность_мс=300):
        if действие_img:
            self.показать_фото(действие_img)
            self.root.after(длительность_мс, lambda: self.показать_фото(self.нормальное))

    def показать_усталость(self):
        if self.устал:
            self.показать_фото(self.устал)
            self.root.after(2000, lambda: self.показать_фото(self.нормальное))
        messagebox.showwarning("тамагочи устал", "нет сил, иди спать")

    def данные(self):
        #обновляем прогресс-бары
        self.вода_бар['value'] = self.вода
        self.еда_бар['value'] = self.еда
        self.энергия_бар['value'] = self.энергия
        self.сон_бар['value'] = self.сон

        #обновляю текстовые метки
        self.деньги_лейбл.config(text=f"деньги: {self.деньги}")
        self.возраст_лейбл.config(text=f"возраст: {self.возраст}")

        #проверка смерти
        if self.вода <= 0:
            self.конец("он погиб от жажды, надо было чаще поить его")
        elif self.еда <= 0:
            self.конец("он погиб от голода, надо было чаще кормить его")
        elif self.возраст >= 70:
            self.конец("он умер от старости... ему было 70 лет.")

    def конец(self, message):
        messagebox.showinfo("игра окончена", message)
        self.root.destroy()

    def начать_старение(self):
        self.возраст += 1
        self.данные()
        self.root.after(10000, self.начать_старение)

    def пить(self):
        if self.звук_пить:
            self.звук_пить.play()
        self.вода = min(100, self.вода + 20)
        self.энергия = max(0, self.энергия - 5)
        self.данные()
        self.показать_действие(self.пьёт, 350)

    def есть(self):
        if self.звук_есть:
            self.звук_есть.play()

        if self.деньги >= 10:
            self.еда = min(100, self.еда + 20)
            self.деньги -= 10
            self.данные()
            self.показать_действие(self.ест, 550)
        else:
            messagebox.showwarning("нет денег!!!!!!!", "иди работай")

    def работа(self):

        if self.звук_работы:
            self.звук_работы.play()

        if self.энергия >= 20:
            self.деньги += 30
            self.энергия -= 3
            self.вода = max(0, self.вода - 10)
            self.еда = max(0, self.еда - 10)
            self.данные()
            self.показать_действие(self.работает, 350)
        else:
            self.показать_усталость()

    def спать(self):
        if self.звук_спать:
            self.звук_спать.play()
        self.сон = 100
        self.энергия = 100
        self.вода = max(0, self.вода - 10)
        self.еда = max(0, self.еда - 10)
        self.данные()
        self.показать_действие(self.спит, 6500)

root = tk.Tk()
app = Тамагочи(root)
root.mainloop()