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
    canvas.create_circle(width)
