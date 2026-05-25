#import libraries........
import turtle
import time
import random

#variables & lists.........
segments= []
score=0
high_score=0

#set window.............
wn= turtle.Screen()
wn.bgcolor("green")
wn.setup(width=600, height=600)
wn.title("Snake Game")
wn.tracer(0)

#set head.............
head= turtle.Turtle()
head.direction= "stop"
head.color("black")
head.penup()
head.goto(0,0)
head.shape("square")
head.speed(0)

#set food..............
food= turtle.Turtle()
food.penup()
food.color("red")
food.shape("circle")
food.goto(0,100)
food. speed(0)

#set pen.............
pen= turtle.Turtle()
pen.penup()
pen.speed(0)
pen.hideturtle()
pen.goto(0,250)
pen.write("Score: 0 High Score: 0",align="center", font=("Courier",24, "normal"))

#head movement...............
def head_move():
    if head.direction== "up":
        head.sety(head.ycor()+20)
    if head.direction== "down":
        head.sety(head.ycor()-20)
    if head.direction== "right":
        head.setx(head.xcor()+20)
    if head.direction== "left":
        head.setx(head.xcor()-20)

#head directions..............
def move_up():
    if head.direction != "down":
        head.direction= "up"
def move_down():
    if head.direction != "up":
        head.direction= "down"
def move_right():
    if head.direction !="left":
        head.direction= "right"
def move_left():
    if head.direction !="right":
        head.direction= "left"

#keyboard listening..........
wn.listen()
wn.onkeypress(move_up, "Up")
wn.onkeypress(move_down, "Down")
wn.onkeypress(move_right, "Right")
wn.onkeypress(move_left, "Left")

#food collide............
def food_collide():
    global score, high_score
    if head.distance(food)<20:
        x= random.randint(-290,290)
        y= random.randint(-290,290)
        food.goto(x,y)
        
        #create body segments...............
        new_segment= turtle.Turtle()
        new_segment.shape("square")
        new_segment.color("grey")
        new_segment.penup()
        new_segment.speed(0)
        segments.append(new_segment)

        #increase score.................
        score +=1
        if score> high_score:
            high_score=score
            pen.clear()
            pen.write("Score: {} High Score: {}".format(score,high_score), align="center", font=("Courier",24,"normal"))

    #move all the segments but segment[0]..............
    for index in range(len(segments)-1,0,-1):
        x= segments[index-1].xcor()
        y= segments[index-1].ycor()
        segments[index].goto(x,y)    

    #move segment[0]................
    if len(segments)>0:
        x=head.xcor()
        y= head.ycor()
        segments[0].goto(x,y)

#edge collide..............
def edge_collide():
    global score, high_score
    if (head.xcor()<-290 or head.xcor()>290 or head.ycor()<-290 or head.ycor()>290):
        time.sleep(1)
        head.goto(0,0)
        head.direction="stop"  

        #hide segments...........
        for segment in segments:
            segment.goto(1000,1000)
        segments.clear()     

        #set score..........
        score=0
        pen.clear()
        pen.write("Score: {} High Score: {}".format(score,high_score), align="center", font=("Courier", 24, "normal"))

#body collide..................
def body_collide():
    global score, high_score
    for segment in segments:
        if segment.distance(head)<20:
            time.sleep(1)
            head.goto(0,0)
            head.direction="stop"

            #hide segments...........
            for segment in segments:
                segment.goto(1000,1000)
            segments.clear()  

            #set score..........
            score=0
            pen.clear()
            pen.write("Score: {} High Score: {}".format(score,high_score), align="center", font=("Courier", 24, "normal"))

#main loop..............
def gameloop():
    wn.update()
    time.sleep(0.01)
    food_collide()
    head_move()
    edge_collide()
    body_collide()
    wn.ontimer(gameloop,100)
gameloop()
wn.mainloop()
