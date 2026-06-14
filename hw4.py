import turtle as t




t.speed(0)

# Crust
t.penup()
t.goto(0, -80)
t.pendown()
t.color("orange")
t.begin_fill()
t.circle(80)
t.end_fill()

# Cheese
t.penup()
t.goto(0, -70)
t.pendown()
t.color("yellow")
t.begin_fill()
t.circle(70)
t.end_fill()

# Slice lines
t.color("black")

t.penup()
t.goto(-70, 0)
t.pendown()
t.goto(70, 0)

t.penup()
t.goto(0, -70)
t.pendown()
t.goto(0, 70)

t.penup()
t.goto(-50, -50)
t.pendown()
t.goto(50, 50)

t.penup()
t.goto(-50, 50)
t.pendown()
t.goto(50, -50)

# Pepperoni 1
t.penup()
t.goto(20, 20)
t.pendown()
t.color("red")
t.begin_fill()
t.circle(6)
t.end_fill()

# Pepperoni 2
t.penup()
t.goto(-25, 25)
t.pendown()
t.begin_fill()
t.circle(6)
t.end_fill()

# Pepperoni 3
t.penup()
t.goto(20, -25)
t.pendown()
t.begin_fill()
t.circle(6)
t.end_fill()

# Pepperoni 4
t.penup()
t.goto(-25, -25)
t.pendown()
t.begin_fill()
t.circle(6)
t.end_fill()



t.penup()
t.goto(-25, 25)
t.pendown()
t.begin_fill()
t.circle(6)
t.end_fill()

t.penup()
t.goto(20, -25)
t.pendown()
t.begin_fill()
t.circle(6)
t.end_fill()

t.penup()
t.goto(-25, -25)
t.pendown()
t.begin_fill()
t.circle(6)
t.end_fill()


t.mainloop()