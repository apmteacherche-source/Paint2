# Створити вікно
# Створити канвас, яке має бути нижче за всі наступні кнопки та перемикачі. Задати канвас для файлу drawing.py
# Створити кнопки для перемикання функцій: малювання(кісточка), лінія, квадрат, круг(овал), стирачки.
# Створити кнопки для перемикання кольорів,
# Створити повзунок для зміни товщини
# Задати події для Canvas

import tkinter as tk
import Back1 as B1
import Back2 as B2
from Back1 import width

root = tk.Tk()
root.geometry("1200x1000+500+100")
root.configure(background="Gray")

canvas = tk.Canvas(bg="White",height=700,width=900).place(x=0,y=0)
B1.Set_Canvas(canvas)

button_1 = tk.Button(text = " 🖌  \n\n пензлик",height=5,width=10,font =5,fg = "Brown").place(y=10,x=912.5)
button_2 = tk.Button(text = " —  \n\n лінія",height=5,width=10,font =5,fg = "Gray").place(y=10,x=1065)
root.mainloop()