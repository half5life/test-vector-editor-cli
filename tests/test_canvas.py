import pytest
from src.canvas import Canvas
from src.shapes import Point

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
