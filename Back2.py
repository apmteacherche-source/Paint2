import Back1 as B1

first_x = -1
first_y = -1

def Draw_Rectangle(event):
    if first_x >= 0:
        canvas.delete("preview")
        canvas.create_rectangle(first_x , first_y, event_x, event_y, outline= B1.color, tag="preview")
    else:
        first_x = event.x
        first_y = event.y
def Draw_Line(event):
    if first_x >= 0:
        canvas.delete("preview")
        canvas.create_line(first_x , first_y, event_x, event_y, outline= B1.color, tag="preview")
    else:
        first_x = event.x
        first_y = event.y
def Draw_Oval(event):
    if first_x >= 0:
        canvas.delete("preview")
        canvas.create_oval(first_x , first_y, event_x, event_y, outline= B1.color, tag="preview")
    else:
        first_x = event.x
        first_y = event.y
def Canvas_final():
    if B1.mode == "Rectangle":
        canvas.create_rectangle(first_x , first_y, event_x, event_y, outline= B1.color)
    if B1.mode == "Oval":
        canvas.create_oval(first_x, first_y, event_x, event_y, outline=B1.color)
    if B1.mode == "Line":
        canvas.create_line(first_x, first_y, event_x, event_y, outline=B1.color)
    else:
        print("хто-то ошибся")