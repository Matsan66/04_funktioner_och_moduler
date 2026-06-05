import turtle as t
import math

def draw_square(length):
    """
    Draws a square on the canvas
    :param length:
    """
    for i in range(4):
        t.forward(length)
        t.left(90)

def move_next(distance):
    t.penup()
    t.forward(distance)
    t.pendown()

def draw_circle(forward_length, turn_length):
    for i in range(360):
        t.forward(forward_length)
        t.right(turn_length)

def draw_line():
    t.penup()
    t.goto(-200,0)
    t.pendown()
    t.forward(400)

def draw_p():
    t.penup()
    t.goto(-190,10)
    t.pendown()
    t.left(90)
    t.forward(80)
    t.right(90)
    t.circle(-25, 180)

def draw_y():
    t.penup()
    t.goto(-155, 90)
    t.pendown()
    t.right(230)
    t.forward(50)
    t.penup()
    t.goto(-100, 90)
    t.pendown()
    t.goto(-155, 10)


def draw_t():
    t.penup()
    t.goto(-90, 90)
    t.pendown()
    t.goto(-30, 90)
    t.penup()
    t.goto(-60, 90)
    t.pendown()
    t.goto(-60, 10)

def draw_h():
    t.penup()
    t.goto(-20, 10)
    t.pendown()
    t.goto(-20, 90)
    t.penup()
    t.goto(-20, 45)
    t.pendown()
    t.goto(30, 45)
    t.penup()
    t.goto(30, 10)
    t.pendown()
    t.goto(30, 90)

def draw_o():
    t.penup()
    t.goto(70, 90)
    t.pendown()

    cx = 80  # center of ellips x
    cy = 50  # center of ellips y

    width = 60 # ellips width
    height = 85 # ellips height

    t.penup()

    for a in range(361):
        x = cx + (width / 2) * math.cos(math.radians(a))
        y = cy + (height / 2) * math.sin(math.radians(a))

        if a == 0:
            t.goto(x, y)
            t.pendown()
        else:
            t.goto(x, y)

def draw_n():
    t.penup()
    t.goto(120, 10)
    t.pendown()
    t.goto(120, 90)
    t.goto(170, 10)
    t.goto(170, 90)




def main():

    # draw_circle(2, 1)
    draw_line()
    draw_p()
    draw_y()
    draw_t()
    draw_h()
    draw_o()
    draw_n()

    t.mainloop()

if __name__ == "__main__":
    main()