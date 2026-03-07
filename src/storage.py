import json
import os
from src.shapes import Shape, Point, Line, Circle, Square, Rectangle, Oval
from src.canvas import Canvas

DATA_FILE = "data.json"

def shape_to_dict(shape: Shape) -> dict:
    data = {"type": shape.name, "id": shape.id}
    if isinstance(shape, Point):
        data.update({"x": shape.x, "y": shape.y})
    elif isinstance(shape, Line):
        data.update({"start": shape_to_dict(shape.start), "end": shape_to_dict(shape.end)})
    elif isinstance(shape, Circle):
        data.update({"center": shape_to_dict(shape.center), "radius": shape.radius})
    elif isinstance(shape, Square):
        data.update({"top_left": shape_to_dict(shape.top_left), "side_length": shape.side_length})
    elif isinstance(shape, Rectangle):
        data.update({"top_left": shape_to_dict(shape.top_left), "width": shape.width, "height": shape.height})
    elif isinstance(shape, Oval):
        data.update({"center": shape_to_dict(shape.center), "radius_x": shape.radius_x, "radius_y": shape.radius_y})
    return data

def dict_to_shape(data: dict) -> Shape:
    try:
        shape_type = data["type"]
        shape_id = data["id"]
        if shape_type == "Point":
            shape = Point(data["x"], data["y"])
        elif shape_type == "Line":
            shape = Line(dict_to_shape(data["start"]), dict_to_shape(data["end"]))
        elif shape_type == "Circle":
            shape = Circle(dict_to_shape(data["center"]), data["radius"])
        elif shape_type == "Square":
            shape = Square(dict_to_shape(data["top_left"]), data["side_length"])
        elif shape_type == "Rectangle":
            shape = Rectangle(dict_to_shape(data["top_left"]), data["width"], data["height"])
        elif shape_type == "Oval":
            shape = Oval(dict_to_shape(data["center"]), data["radius_x"], data["radius_y"])
        else:
            raise ValueError(f"Unknown shape type: {shape_type}")
        
        shape.id = shape_id
        return shape
    except KeyError as e:
        raise ValueError(f"Missing required data field {e} for shape type {data.get('type', 'Unknown')}")

def load_canvas(filepath: str = DATA_FILE, raise_errors: bool = False) -> Canvas:
    canvas = Canvas()
    if os.path.exists(filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
                for shape_data in data:
                    canvas.add_shape(dict_to_shape(shape_data))
        except (json.JSONDecodeError, ValueError) as e:
            if raise_errors:
                raise
            print(f"Warning: Could not load data from {filepath}: {e}")
    elif raise_errors:
        raise FileNotFoundError(f"File {filepath} not found.")
    return canvas

def save_canvas(canvas: Canvas, filepath: str = DATA_FILE) -> None:
    data = [shape_to_dict(shape) for shape in canvas.get_all()]
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
