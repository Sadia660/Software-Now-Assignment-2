
import turtle
import math

def draw_pattern(t, length, depth, sides, angle):

    # Base case: if depth is 0, draw a straight line.
    if depth == 0:
        t.forward(length)
        return

    # Recursive step: apply the pattern rules for an outward-pointing indentation.
    new_length = length / 3.0
    
    # First segment
    draw_pattern(t, new_length, depth - 1, sides, angle)
    
    # Second segment (indentation)
    t.right(60)
    draw_pattern(t, new_length, depth - 1, sides, angle)
    t.left(120)
    
    # Third segment
    draw_pattern(t, new_length, depth - 1, sides, angle)
    t.right(60)
    
    # Fourth segment
    draw_pattern(t, new_length, depth - 1, sides, angle)


def main():


    try:
        num_sides = int(input("Enter the number of sides: "))
        side_length = int(input("Enter the side length: "))
        recursion_depth = int(input("Enter the recursion depth: "))
    except ValueError:
        print("Invalid input. Please enter integers for all parameters.")
        return

    screen = turtle.Screen()
    screen.bgcolor("white")
    t = turtle.Turtle()
    t.speed("fastest")
    t.color("black")
    t.pensize(2)
    
    
    if num_sides == 2:
        angle = 90
    else:
        angle = 360 / num_sides

    
    
    # Position the turtle to center the shape.
    t.penup()
    t.pendown()

    # Draw the initial polygon by repeatedly calling the recursive function.
    for _ in range(num_sides):
        draw_pattern(t, side_length, recursion_depth, num_sides, angle)
        t.right(angle)
        t.pendown()
    
    t.hideturtle()
    screen.mainloop()

if __name__ == "__main__":
    main()
