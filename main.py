from turtle import Turtle, Screen

import another_module
from another_module import another_variable

print(another_module.another_variable)

timmy = Turtle()

print(timmy)

timmy.shape("turtle")
timmy.color("DarkBlue")
timmy.forward(100)

my_screen = Screen()
print(my_screen.canvheight)
my_screen.exitonclick()