import turtle
import random


class ShapeDrawer:
    def __init__(self):
        turtle.colormode(255)

    def random_color(self):
        return (
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )

    def draw_polygon(self, sides, size, orientation, position, color, thickness):
        turtle.penup()
        turtle.goto(position)
        turtle.setheading(orientation)
        turtle.pensize(thickness)
        turtle.color(color)
        turtle.pendown()

        for _ in range(sides):
            turtle.forward(size)
            turtle.left(360 / sides)

        turtle.penup()



class BaseArt:
    def __init__(self):
        turtle.speed(0)
        turtle.bgcolor("black")
        turtle.tracer(0)
        self.drawer = ShapeDrawer()

    def random_position(self):
        return (
            random.randint(-300, 300),
            random.randint(-250, 250)
        )



class Art1(BaseArt):
    def draw(self):
        for _ in range(25):
            sides = random.randint(3, 5)
            size = random.randint(20, 120)
            orientation = random.randint(0, 360)
            pos = self.random_position()
            color = self.drawer.random_color()
            thickness = random.randint(1, 6)

            self.drawer.draw_polygon(sides, size, orientation, pos, color, thickness)

        turtle.update()



class Art2(BaseArt):
    def draw(self):
        for _ in range(40):
            sides = random.randint(3, 6)
            size = random.randint(30, 90)
            pos = self.random_position()
            orientation = random.randint(0, 360)
            color = self.drawer.random_color()
            thickness = 2

            self.drawer.draw_polygon(sides, size, orientation, pos, color, thickness)

        turtle.update()



class Art3(BaseArt):
    def draw(self):
        pass

class Art4(BaseArt):
    def draw(self):
        pass

class Art5(BaseArt):
    def draw(self):
        pass

class Art6(BaseArt):
    def draw(self):
        pass

class Art7(BaseArt):
    def draw(self):
        pass

class Art8(BaseArt):
    def draw(self):
        pass

class Art9(BaseArt):
    def draw(self):
        pass



class ArtGenerator:
    def run(self):
        choice = int(input("Which art do you want to generate? Enter 1–9: "))

        art_map = {
            1: Art1,
            2: Art2,
            3: Art3,
            4: Art4,
            5: Art5,
            6: Art6,
            7: Art7,
            8: Art8,
            9: Art9,
        }

        if choice not in art_map:
            print("Invalid choice")
            return

        art = art_map[choice]()  
        art.draw()

        turtle.done()



if __name__ == "__main__":
    ArtGenerator().run()
