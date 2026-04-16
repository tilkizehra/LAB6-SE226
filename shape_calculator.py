import geometry_utils
shapeType=input("enter shape type (circle, rectangle, or triangle) ")
dict={"circle area":geometry_utils.circle_area(),
      "circle perimeter": geometry_utils.circle_perimeter(),
      "rectangle area":geometry_utils.rectangle_area(),
      "rectangle perimeter": geometry_utils.rectangle_perimeter(),
      "triangle area":geometry_utils.triangle_area() }
try:
    if shapeType=="circle":
        r=float(input("enter radius:"))
        area=dict[shapeType](r)
        perimeter=dict[shapeType](r)
        print("area: ",area)
        print("perimeter: ",perimeter)
    elif shapeType =="rectangle":
        width=float(input("enter width: "))
        height=float(input("enter height: "))
        area=dict[shapeType](width,height)
        perimeter=dict[shapeType](width,height)
        print("area: ", area)
        print("perimeter: ", perimeter)
    elif shapeType =="triangle":
        base=float(input("enter base: "))
        height=float(input("enter height: "))
        area=dict[shapeType](base,height)
        print("area: ", area)
    else:
        raise ValueError("Invalid shape")
except Exception as e:
    print("error:",e)











