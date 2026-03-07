import pytest
import math
from src.canvas import Canvas
from src.shapes import Point, Line, Circle, Square, Rectangle, Oval

def test_canvas_add_shape():
    canvas = Canvas()
    point = Point(1.0, 2.0)
    canvas.add_shape(point)
    assert len(canvas.get_all()) == 1
    assert canvas.get_all()[0] == point

def test_canvas_remove_existing_shape():
    canvas = Canvas()
    point = Point(1.0, 2.0)
    canvas.add_shape(point)
    
    assert canvas.remove_shape(point.id) is True
    assert len(canvas.get_all()) == 0

def test_canvas_remove_nonexistent_shape():
    canvas = Canvas()
    assert canvas.remove_shape("nonexistent-id") is False

def test_canvas_get_all():
    canvas = Canvas()
    p1 = Point(0, 0)
    p2 = Point(1, 1)
    
    canvas.add_shape(p1)
    canvas.add_shape(p2)
    
    shapes = canvas.get_all()
    assert len(shapes) == 2
    assert p1 in shapes
    assert p2 in shapes

def test_canvas_clear():
    canvas = Canvas()
    canvas.add_shape(Point(0, 0))
    canvas.add_shape(Point(1, 1))
    assert len(canvas.get_all()) == 2
    
    canvas.clear()
    assert len(canvas.get_all()) == 0

def test_point_area():
    p = Point(1, 2)
    assert p.area() == 0.0

def test_line_area():
    p1 = Point(0, 0)
    p2 = Point(1, 1)
    line = Line(p1, p2)
    assert line.area() == 0.0

def test_circle_area():
    radius = 5.0
    circle = Circle(Point(0, 0), radius)
    assert circle.area() == math.pi * (radius ** 2)

def test_square_area():
    side = 4.0
    square = Square(Point(0, 0), side)
    assert square.area() == side ** 2

def test_rectangle_area():
    rect = Rectangle(Point(0, 0), 4.0, 5.0)
    assert rect.area() == 20.0

def test_oval_area():
    oval = Oval(Point(0, 0), 3.0, 2.0)
    assert oval.area() == pytest.approx(math.pi * 3.0 * 2.0)

def test_shape_repr_contains_area():
    circle = Circle(Point(0, 0), 5.0)
    square = Square(Point(0, 0), 4.0)
    rect = Rectangle(Point(0, 0), 4.0, 5.0)
    oval = Oval(Point(0, 0), 3.0, 2.0)
    
    assert "area=" in repr(circle)
    assert "area=" in repr(square)
    assert "area=" in repr(rect)
    assert "area=" in repr(oval)

