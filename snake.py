#Import libraries..............................
import turtle
import time
import tkinter
import random

#Variables & Lists...............................
#delay=0.1
score= 0
high_score= 0
segments= []
colors = ["grey", "blue", "yellow", "purple", "orange", "pink"]

#Window Configuration...........................
wn= turtle.Screen()
wn.title("Snake Game")
wn.bgcolor("green")
wn.setup(width=600,height=600)
wn.tracer(0)

#Head Configuration.............................
head= turtle.Turtle()
head.color("black")
head.direction="stop"
head.speed(0)
head.goto(0,0)
head.penup()
head.shape("square")

#Food Configuration.............................
food= turtle.Turtle()
food.color("red")
food.penup()
food.goto(0,100)
food.shape("circle")

#Pen Configuration..............................
pen= turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.goto(0,260)
pen.pensize()
pen.write("Score: 0  High Score: 0", align="center", font=("Courier",24, "normal"))

#Head Movement Function.........................
def move():
    if head.direction=="up":
        y= head.ycor()
        head.sety(y+20)
    if head.direction=="down":
        y= head.ycor()
        head.sety(y-20)
    if head.direction=="right":
        x= head.xcor()
        head.setx(x+20)
    if head.direction=="left":
        x= head.xcor()
        head.setx(x-20)

#Head Directons Funcions........................
def move_up():
    if head.direction != "down":
        head.direction="up"
def move_down():
    if head.direction != "up":
        head.direction="down"
def move_right():
    if head.direction != "left":
        head.direction="right"
def move_left():
    if head.direction != "right":
        head.direction="left"

#Keyboard Arrows Listening.........................
wn.listen()
wn.onkeypress(move_up,"Up")
wn.onkeypress(move_down,"Down")
wn.onkeypress(move_right,"Right")
wn.onkeypress(move_left,"Left")

#Food Collide Function..............................
def food_collide():
    global score, high_score

    #move the food..................................
    if head.distance(food)<20:
        x= random.randint(-290,290)
        y= random.randint(-290,290)
        food.goto(x,y)
        #delay=0.001

        #Add a segment..............................
        new_segment= turtle.Turtle()
        #new_segment.speed(1)
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("grey")
        #new_segment.color(colors[len(segments) % len(colors)])
        new_segment.penup()
        segments.append(new_segment)

        #Change the score & Edit pen.........................
        score += 1
        if score> high_score:
            high_score= score
            pen.clear()
            pen.write("Score: {}  High Score: {}".format(score, high_score), align="center",font=("courier",24,"normal"))

    #Move the segments...............................
    for index in range(len(segments)-1,0,-1):
        x=segments[index-1].xcor()
        y= segments[index-1].ycor()
        segments[index].goto(x,y)

    #Move segment[0].................................
    if len(segments)>0:
        x= head.xcor()
        y= head.ycor()
        segments[0].goto(x,y)

#Touched the Edge Function.......................
def touched_edge():
    global score
    if head.xcor()>290 or head.xcor()< -290 or head.ycor()> 290 or head.ycor()< -290:
        time.sleep(1)
        head.goto(0,0)
        head.direction="stop"
        
        #Hide the segments...........................
        for segment in segments:
            segment.goto(1000,1000)
        segments.clear()

        #Change the score & Edit pen..............................
        score=0
        pen.clear()
        pen.write("Score: {} High_Score: {} ".format(score, high_score), align="center", font=("Courier",24, "normal"))
        
#Body Collide Function...........................
def body_collide():
    global score
    for segment in segments:
        if segment.distance(head)< 20:
            time.sleep(1)
            head.goto(0,0)
            head.direction="stop"
            
            #Hide the segments...........................
            for segment in segments:
                segment.goto(1000,10000)
            segments.clear() 

            #Change the score & Edit pen..............................
            score=0
            pen.clear()
            pen.write("Score: {} High Score: {}".format(score,high_score), align="center", font=("Courier",24,"normal"))          

#Main Loop.....................................
while True:
    try:
        wn.update()
        food_collide()
        move()
        body_collide()
        time.sleep(0.1)
        #time.sleep(0.4)
        touched_edge()

    except (turtle.Terminator, tkinter.TclError):
        break

#wn.mainloop()
