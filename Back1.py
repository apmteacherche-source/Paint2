mode = "Draw"
color = "black"
canvas = 0
width = 1
mode=0
def Set_Canvas(cnv):
    global canvas
    canvas = cnv
def Set_Color(cnv):
    global color
    color = cnv
def Set_Width(cnv):
    global width
    width = cnv
# def Canvas_Draw(event):
def Mode_Draw(event):
    canvas.create_oval(event.x-width, event.y-width,event.x+width, event.y+width, fill = color, outline=color)
def Set_Mode(m):
    global mode
    mode = m
def Mode_Rubber(event):
    canvas.create_oval(event.x-width, event.y-width,event.x+width, event.y+width, fill = color, outline=white)
def Canvas_Draw(event):