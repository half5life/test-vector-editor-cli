from src.shapes import Shape

class Canvas:
    """Manager for storing and managing shapes."""
    
    def __init__(self) -> None:
        self._shapes: dict[str, Shape] = {}

    def add_shape(self, shape: Shape) -> None:
        """Adds a shape to the canvas."""
        self._shapes[shape.id] = shape

    def remove_shape(self, shape_id: str) -> bool:
        """Removes a shape by its ID. Returns True if removed, False otherwise."""
        if shape_id in self._shapes:
            del self._shapes[shape_id]
            return True
        return False

    def get_all(self) -> list[Shape]:
        """Returns a list of all shapes on the canvas."""
        return list(self._shapes.values())

    def clear(self) -> None:
        """Removes all shapes from the canvas."""
        self._shapes.clear()
