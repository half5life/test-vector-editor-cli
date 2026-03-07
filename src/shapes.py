import abc
import math
import uuid

class Shape(abc.ABC):
    """Abstract base class for all shapes."""
    def __init__(self) -> None:
        self.id: str = str(uuid.uuid4())

    @abc.abstractmethod
    def __repr__(self) -> str:
        pass

    @property
    @abc.abstractmethod
    def name(self) -> str:
        """Returns the name of the shape type."""
        pass
        
    @abc.abstractmethod
    def area(self) -> float:
        """Returns the area of the shape."""
        pass


class Point(Shape):
    """Class representing a point in 2D space."""
    def __init__(self, x: float, y: float) -> None:
        super().__init__()
        self.x: float = x
        self.y: float = y

    @property
    def name(self) -> str:
        return "Point"

    def area(self) -> float:
        return 0.0

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    def __repr__(self) -> str:
        return f"Point(id='{self.id}', x={self.x}, y={self.y})"


class Line(Shape):
    """Class representing a line segment between two points."""
    def __init__(self, start: Point, end: Point) -> None:
        super().__init__()
        self.start: Point = start
        self.end: Point = end

    @property
    def name(self) -> str:
        return "Line"

    def area(self) -> float:
        return 0.0

    def __str__(self) -> str:
        return f"Start: {self.start}, End: {self.end}"

    def __repr__(self) -> str:
        return f"Line(id='{self.id}', start={self.start}, end={self.end})"


class Circle(Shape):
    """Class representing a circle."""
    def __init__(self, center: Point, radius: float) -> None:
        super().__init__()
        self.center: Point = center
        self.radius: float = radius

    @property
    def name(self) -> str:
        return "Circle"

    def area(self) -> float:
        return math.pi * (self.radius ** 2)

    def __str__(self) -> str:
        return f"Center: {self.center}, Radius: {self.radius}"

    def __repr__(self) -> str:
        return f"Circle(id='{self.id}', center={self.center}, radius={self.radius}, area={self.area():.2f})"


class Square(Shape):
    """Class representing a square."""
    def __init__(self, top_left: Point, side_length: float) -> None:
        super().__init__()
        self.top_left: Point = top_left
        self.side_length: float = side_length

    @property
    def name(self) -> str:
        return "Square"

    def area(self) -> float:
        return self.side_length ** 2

    def __str__(self) -> str:
        return f"Top-left: {self.top_left}, Side: {self.side_length}"

    def __repr__(self) -> str:
        return f"Square(id='{self.id}', top_left={self.top_left}, side_length={self.side_length}, area={self.area():.2f})"


class Rectangle(Shape):
    """Class representing a rectangle."""
    def __init__(self, top_left: Point, width: float, height: float) -> None:
        super().__init__()
        self.top_left: Point = top_left
        self.width: float = width
        self.height: float = height

    @property
    def name(self) -> str:
        return "Rectangle"

    def area(self) -> float:
        return self.width * self.height

    def __str__(self) -> str:
        return f"Top-left: {self.top_left}, Width: {self.width}, Height: {self.height}"

    def __repr__(self) -> str:
        return f"Rectangle(id='{self.id}', top_left={self.top_left}, width={self.width}, height={self.height}, area={self.area():.2f})"


class Oval(Shape):
    """Class representing an oval."""
    def __init__(self, center: Point, radius_x: float, radius_y: float) -> None:
        super().__init__()
        self.center: Point = center
        self.radius_x: float = radius_x
        self.radius_y: float = radius_y

    @property
    def name(self) -> str:
        return "Oval"

    def area(self) -> float:
        return math.pi * self.radius_x * self.radius_y

    def __str__(self) -> str:
        return f"Center: {self.center}, Radius X: {self.radius_x}, Radius Y: {self.radius_y}"

    def __repr__(self) -> str:
        return f"Oval(id='{self.id}', center={self.center}, radius_x={self.radius_x}, radius_y={self.radius_y}, area={self.area():.2f})"
