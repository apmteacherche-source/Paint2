import Back1.py

first_x = -1
first_y = -1

def Draw_Rectangle(event):
    if first_x >= 0:
        canvas.delete("preview")
        canvas.create_rectangle(first_x , first_y)
# def z(event):
#     canava.create_rectangle(event.x-50, event.y-50, event.x+50, event.y+50, fill="red", outline= "red")