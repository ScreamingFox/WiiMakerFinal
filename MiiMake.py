class Mii:
    def __init__(self, name, fav_color):
        self.name = name
        self.fav_color = fav_color




class Head(Mii):
    def __init__(self, shape, blush, wrinkle, color):
        self.shape = shape
        self.blush = blush
        self.wrinkle = wrinkle
        self.color = color

class Body(Mii):
    def __init__(self, height, weight):
        self.height = height
        self.weight = weight