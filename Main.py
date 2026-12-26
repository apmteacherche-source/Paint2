import tkinter as tk
import Back1 as B1
import Back2 as B2

root = tk.Tk()
root.geometry("1200x1000+500+100")
root.configure(background="Gray")

canvas = tk.Canvas(bg="White",height=700,width=900).place(x=0,y=0)
B1.Set_Canvas(canvas)

button = tk.Button
root.mainloop()