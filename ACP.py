import math
class Polygon:
    def __init__(self, name: str):
        self.name = name
    def calculate_area(self) -> float:
        raise NotImplementedError("Subclasses must implement this method.")

class Rectangle(Polygon):
    def __init__(self, width: float, height: float):
        super().__init__("Rectangle")  
        self.width = width
        self.height = height
    def calculate_area(self) -> float:
        return self.width * self.height


class Triangle(Polygon):
    def __init__(self, base: float, height: float):
        super().__init__("Triangle")
        self.base = base
        self.height = height
    def calculate_area(self) -> float:
        return 0.5 * self.base * self.height

if __name__ == "__main__":
    print(" Polygon Area Calculator \n")
    rect = Rectangle(width=10.0, height=5.0)
    tri = Triangle(base=6.0, height=4.0)
    shapes = [rect, tri]
    for shape in shapes:
        area = shape.calculate_area()
        print(f"Shape: {shape.name}")
        print(f"Calculated Area: {area:.2f}\n")
