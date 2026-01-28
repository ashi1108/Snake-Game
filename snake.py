import turtle
import time
import random


delay = 0.1
segments=[]
score = 0
highscore = 0


wn= turtle.Screen()
wn.title("Snake Game")
wn.bgcolor("blue")
wn.setup(width=500,height=500)
wn.tracer(0)


head = turtle.Turtle()
head.shape("square")
head.color("white")
#head.turtlesize(.5)
head.speed(0)
head.penup()
head.goto(0,0)
head.direction="stop"


food = turtle.Turtle()
food.shape("circle")
food.color("yellow")
food.penup()
food.shapesize(0.5,0.5)
food.goto(0,150)



pen=turtle.Turtle()
pen.speed(0)
pen.color("yellow")
pen.penup()
pen.hideturtle()
pen.goto(0,260)
pen.write("Score = 0 HighScore: 0",align="center",font=("Courier",20,"bold"))

def go_up():
    if head.direction!="d0wn":        
        head.direction = "up"

def go_down():
    if head.direction!="up": 
        head.direction = "down"
    
def go_left():
    if head.direction!="right": 
        head.direction = "left"
    
def go_right():
    if head.direction!="left": 
        head.direction = "right"


def move():
    if head.direction == "up":
        y=head.ycor()
        head.sety(y+20)
    if head.direction == "down":
            y=head.ycor()
            head.sety(y-20)
    if head.direction == "left":
            x=head.xcor()
            head.setx(x-20)
    if head.direction == "right":
            x=head.xcor()
            head.setx(x+20)
          

wn.listen()
wn.onkeypress(go_up,"w")
wn.onkeypress(go_down,"s")
wn.onkeypress(go_left,"a")
wn.onkeypress(go_right,"d")






while True:
    wn.update()
    
    if head.xcor()>750 or head.xcor()<-750 or head.ycor()<-379 or head.ycor()>380:
        time.sleep(2)
        head.goto(0,0)
        head.direction="stop"
        for seg in segments:
            seg.goto(1000,1000)
            
        segments.clear()
        
        
        score=0
        pen.clear()
        pen.write("Score = {} High Score = {}".format(score,highscore),align="center",font=("Courier",20,"bold"))
        
        
    
    
    
        
    if head.distance(food)<15:
        x=random.randint(-400,400)
        y=random.randint(-400,400)
        food.goto(x,y)
        
        
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("red")
        new_segment.penup()
        segments.append(new_segment)
        
        
        
        score += 10
        if score>highscore :
            highscore = score
            pen.clear()
            pen.write("Score = {} High Score = {}".format(score,highscore),align="center",font=("Courier",20,"bold"))

        
        

            
            
    for index in range(len(segments)-1,0,-1):
        x=segments[index-1].xcor()
        y=segments[index-1].ycor()
        segments[index].goto(x,y)
    if  len(segments)>0:
        x=head.xcor()
        y=head.ycor()
        segments[0].goto(x,y)
        
        
        
                
    move()
    
    
    for seg in segments:
        if seg.distance(head)<20:
            time.sleep(2)
            head.goto(0,0)
            head.direction="stop"
            for seg in segments:
                seg.goto(500,500)
            segments.clear() 
    
            score=0
            pen.clear()
            pen.write("Score = {} High Score = {}".format(score,highscore),align="center",font=("Courier",20,"bold"))
        
        
           
    
    time.sleep(delay)


wn.mainloop()