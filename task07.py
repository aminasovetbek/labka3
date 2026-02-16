class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def show(self):
        print(f"{self.x}, {self.y}")
    def move(self, x, y):
        self.x = x
        self.y = y
    def dict(self, other):
        dx = self.x - other.x
        dy = self.y - other.y
        return (dx * dx + dy * dy) ** 0.5
x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())
x3, y3 = map(int, input().split())

p1 = Point(x1, y1)
p1.show()

p1.move(x2, y2)
p1.show()

p2 = Point(x3, y3)

d = p1.dict(p2)
print(f"{d:.2f}")
