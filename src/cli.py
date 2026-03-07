import json
import typer
from rich.console import Console
from rich.table import Table
from src.shapes import Point, Line, Circle, Square, Rectangle, Oval
from src.storage import load_canvas, save_canvas

app = typer.Typer(help="Vector Editor CLI", no_args_is_help=True)

@app.command()
def create_point(x: float, y: float):
    """Create a point."""
    canvas = load_canvas()
    point = Point(x, y)
    canvas.add_shape(point)
    save_canvas(canvas)
    typer.echo(f"Created {point}")

@app.command()
def create_line(start_x: float, start_y: float, end_x: float, end_y: float):
    """Create a line."""
    canvas = load_canvas()
    start_point = Point(start_x, start_y)
    end_point = Point(end_x, end_y)
    line = Line(start_point, end_point)
    canvas.add_shape(line)
    save_canvas(canvas)
    typer.echo(f"Created {line}")

@app.command()
def create_circle(center_x: float, center_y: float, radius: float):
    """Create a circle."""
    if radius <= 0:
        typer.echo("Error: Radius must be positive.", err=True)
        raise typer.Exit(code=1)
    canvas = load_canvas()
    center = Point(center_x, center_y)
    circle = Circle(center, radius)
    canvas.add_shape(circle)
    save_canvas(canvas)
    typer.echo(f"Created {circle}")

@app.command()
def create_square(x: float, y: float, side_length: float):
    """Create a square."""
    if side_length <= 0:
        typer.echo("Error: Side length must be positive.", err=True)
        raise typer.Exit(code=1)
    canvas = load_canvas()
    top_left = Point(x, y)
    square = Square(top_left, side_length)
    canvas.add_shape(square)
    save_canvas(canvas)
    typer.echo(f"Created {square}")

@app.command()
def create_rectangle(x: float, y: float, width: float, height: float):
    """Create a rectangle."""
    if width <= 0 or height <= 0:
        typer.echo("Error: Width and height must be positive.", err=True)
        raise typer.Exit(code=1)
    canvas = load_canvas()
    top_left = Point(x, y)
    rectangle = Rectangle(top_left, width, height)
    canvas.add_shape(rectangle)
    save_canvas(canvas)
    typer.echo(f"Created {rectangle}")

@app.command()
def create_oval(center_x: float, center_y: float, radius_x: float, radius_y: float):
    """Create an oval."""
    if radius_x <= 0 or radius_y <= 0:
        typer.echo("Error: Radii must be positive.", err=True)
        raise typer.Exit(code=1)
    canvas = load_canvas()
    center = Point(center_x, center_y)
    oval = Oval(center, radius_x, radius_y)
    canvas.add_shape(oval)
    save_canvas(canvas)
    typer.echo(f"Created {oval}")

@app.command(name="list")
def list_shapes():
    """List all shapes."""
    canvas = load_canvas()
    shapes = canvas.get_all()
    if not shapes:
        typer.echo("Canvas is empty.")
    else:
        console = Console()
        table = Table(title="Shapes on Canvas")
        table.add_column("ID", style="cyan", no_wrap=True)
        table.add_column("Type", style="magenta")
        table.add_column("Details", style="green")
        table.add_column("Area", justify="right", style="blue")

        for shape in shapes:
            table.add_row(
                shape.id,
                shape.name,
                str(shape),
                f"{shape.area():.2f}"
            )
        
        console.print(table)

@app.command()
def delete(shape_id: str):
    """Delete a shape by its ID."""
    canvas = load_canvas()
    if canvas.remove_shape(shape_id):
        save_canvas(canvas)
        typer.echo(f"Deleted shape {shape_id}.")
    else:
        typer.echo(f"Error: Shape {shape_id} not found.", err=True)
        raise typer.Exit(code=1)

@app.command()
def clear():
    """Remove all shapes from the canvas."""
    canvas = load_canvas()
    canvas.clear()
    save_canvas(canvas)
    typer.echo("Canvas cleared.")

@app.command()
def save(filename: str):
    """Save the current canvas to a specified file."""
    canvas = load_canvas()
    try:
        save_canvas(canvas, filename)
        typer.echo(f"Canvas successfully saved to {filename}")
    except Exception as e:
        typer.echo(f"Error saving to {filename}: {e}", err=True)
        raise typer.Exit(code=1)

@app.command()
def load(filename: str):
    """Load canvas from a specified file and overwrite the current canvas."""
    try:
        canvas = load_canvas(filename, raise_errors=True)
        save_canvas(canvas)
        typer.echo(f"Canvas successfully loaded from {filename}")
    except FileNotFoundError:
        typer.echo(f"Error: File '{filename}' not found.", err=True)
        raise typer.Exit(code=1)
    except json.JSONDecodeError:
        typer.echo(f"Error: File '{filename}' contains invalid JSON.", err=True)
        raise typer.Exit(code=1)
    except ValueError as e:
        typer.echo(f"Error: Invalid shape data in '{filename}': {e}", err=True)
        raise typer.Exit(code=1)
    except Exception as e:
        typer.echo(f"Error loading from '{filename}': {e}", err=True)
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
