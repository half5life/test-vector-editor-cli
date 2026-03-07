import pytest
from src.shapes import Point, Rectangle, Oval
from src.storage import shape_to_dict, dict_to_shape

def test_shape_to_dict_rectangle():
    rect = Rectangle(Point(1.0, 2.0), 10.0, 5.0)
    data = shape_to_dict(rect)
    
    assert data["type"] == "Rectangle"
    assert data["id"] == rect.id
    assert data["top_left"]["type"] == "Point"
    assert data["top_left"]["x"] == 1.0
    assert data["top_left"]["y"] == 2.0
    assert data["width"] == 10.0
    assert data["height"] == 5.0

def test_dict_to_shape_rectangle():
    data = {
        "type": "Rectangle",
        "id": "test-rect-id",
        "top_left": {
            "type": "Point",
            "id": "test-point-id",
            "x": 1.0,
            "y": 2.0
        },
        "width": 10.0,
        "height": 5.0
    }
    
    shape = dict_to_shape(data)
    
    assert isinstance(shape, Rectangle)
    assert shape.id == "test-rect-id"
    assert shape.top_left.x == 1.0
    assert shape.top_left.y == 2.0
    assert shape.width == 10.0
    assert shape.height == 5.0

def test_shape_to_dict_oval():
    oval = Oval(Point(0.0, 0.0), 3.0, 2.0)
    data = shape_to_dict(oval)
    
    assert data["type"] == "Oval"
    assert data["id"] == oval.id
    assert data["center"]["type"] == "Point"
    assert data["center"]["x"] == 0.0
    assert data["center"]["y"] == 0.0
    assert data["radius_x"] == 3.0
    assert data["radius_y"] == 2.0

def test_dict_to_shape_oval():
    data = {
        "type": "Oval",
        "id": "test-oval-id",
        "center": {
            "type": "Point",
            "id": "test-center-id",
            "x": 0.0,
            "y": 0.0
        },
        "radius_x": 3.0,
        "radius_y": 2.0
    }
    
    shape = dict_to_shape(data)
    
    assert isinstance(shape, Oval)
    assert shape.id == "test-oval-id"
    assert shape.center.x == 0.0
    assert shape.center.y == 0.0
    assert shape.radius_x == 3.0
    assert shape.radius_y == 2.0

def test_dict_to_shape_missing_field():
    data = {
        "type": "Rectangle",
        "id": "test-rect-id",
        "top_left": {
            "type": "Point",
            "id": "test-point-id",
            "x": 1.0,
            "y": 2.0
        },
        "width": 10.0
        # height is missing
    }
    
    with pytest.raises(ValueError, match="Missing required data field"):
        dict_to_shape(data)
