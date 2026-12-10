import csv;

class Mii:
    def __init__(self, name, gender, fav_color, color):
        self.name = name
        self.gender = gender
        self.fav_color = fav_color
        self.color = color
class Head(Mii):
    def __init__(self, shape, blush, wrinkle, color):
        self.shape = shape
        self.blush = blush
        self.wrinkle = wrinkle

class Hair(Mii):
    def __init__(self, shape, flipped, color):
        self.shape = shape
        self.flipped = flipped
        self.color = color
class Eyebrows(Hair):
    def __init__(self, shape, height, separation, rotation, size, thickness, color):
        super.__init__(color)
        self.shape = shape
        self.height = height
        self.separation = separation
        self.rotation = rotation
        self.size = size
        self.thickness = thickness
class FacialHair(Hair):
    def __init__(self, color):
        super().__init__(color)
class Mustache(FacialHair):
    def __init__(self, style, color, height, size):
        super().__init__(color)
        self.style = style
        self.height = height
        self.size = size
class Beard(FacialHair):
    def __init__(self, style, color):
        super().__init__(color)
        self.style = style

class Glasses(Mii):
    def __init__(self, style, height, fav_color, size):
        super().__init__(fav_color)
        self.style = style
        self.height = height
        self.size = size
class Eyes(Mii):
    def __init__(self, style, color, height, separation, rotation, size, thickness):
        self.style = style
        self.color = color
        self.height = height
        self.separation = separation
        self.rotation = rotation
        self.size = size
        self.thickness = thickness
class Nose(Mii):
    def __init__(self, style, color, height, size):
        super().__init__(color)
        self.style = style
        self.height = height
        self.size = size
class Mouth(Mii):
    def __init__(self, style, height, size, thickness):
        self.style = style
        self.height = height
        self.size = size
        self.thickness = thickness

class Body(Mii):
    def __init__(self, height, weight):
        self.height = height
        self.weight = weight




def get_mii_data():
    try:
        x = int(input("enter a number: "))
        x = x - 2
        print(x)
    except ValueError:
        print("error")


get_mii_data()
