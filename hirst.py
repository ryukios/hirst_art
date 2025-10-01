# import colorgram
#
# # Extrai as 20 cores mais comuns (você pode mudar o número)
# colors = colorgram.extract("hirst1.jpg", 20)
#
# # Converte para lista de tuples RGB
# rgb_colors = [(color.rgb.r, color.rgb.g, color.rgb.b) for color in colors]
#
# print(rgb_colors)

#color_list = [(206, 159, 84), (57, 88, 129), (145, 92, 42), (220, 205, 110), (137, 27, 46), (134, 174, 199), (154, 48, 86), (45, 55, 103), (130, 188, 145), (166, 158, 40), (82, 21, 45), (184, 93, 105), (187, 141, 166), (42, 42, 62), (87, 122, 178), (88, 155, 94)]

from turtle import Turtle, Screen
import random

screen = Screen()
screen.colormode(255)

tim = Turtle()
tim.shape("turtle")
tim.color("red")
tim.speed(50)
tim.pensize(1)
tim.penup()
tim.goto(-600, -350)  # você pode ajustar o valor se quiser mais margem
tim.pendown()
color_list = [
    (206, 159, 84), (57, 88, 129), (145, 92, 42), (220, 205, 110), (137, 27, 46), (134, 174, 199),
    (154, 48, 86), (45, 55, 103), (130, 188, 145), (166, 158, 40), (82, 21, 45), (184, 93, 105),
    (187, 141, 166), (42, 42, 62), (87, 122, 178), (88, 155, 94)
]

def get_random_color():
    return random.choice(color_list)

for j in range(10): #sobe a linha

    for i in range(15):  # repete linha
        tim.color(get_random_color())
        tim.begin_fill()
        tim.circle(10)# Draws a circle with a radius of 100 units
        tim.end_fill()
        tim.penup()        # levanta a caneta
        tim.forward(80)  # desenha um pedacinho
        tim.pendown()
    tim.penup()
    tim.goto(-600, -350 + (j + 1) * 80)  # sobe 50px cada linha
    tim.pendown()
screen.exitonclick()






