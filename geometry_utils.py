import math
def circle_area(radius):
    if radius <=0:
        return "none"
    return math.pi*radius**2
def circle_perimeter(radius) :
    if radius <= 0:
        return "none"
    return 2*math.pi*radius**2
def rectangle_area(width, height):
    if width>0 and height>0:
        return width*height
def rectangle_perimeter(width, height):
    if width>0 and height>0:
        return (width+height)*2
def triangle_area(base, height):
    if base> 0 and height>0 :
        return (base*height)/2
