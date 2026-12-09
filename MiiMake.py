class Mii:
    def __init__(self, name, gender, fav_color):
        self.name = name
        self.gender = gender
        self.fav_color = fav_color
class Head(Mii):
    def __init__(self, shape, blush, wrinkle, color):
        self.shape = shape
        self.blush = blush
        self.wrinkle = wrinkle
        self.color = color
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
class Glasses(Mii):
    def __init__(self, style, height, fav_color):
        super().__init__(fav_color)
        self.style = style
        self.height = height
class Eyes(Mii):
    def __init__(self, style, color, height, separation, rotation, size, thickness):
        self.style = style
        self.color = color
        self.height = height
        self.separation = separation
        self.rotation = rotation
        self.size = size
        self.thickness = thickness
class Mouth(Mii):
    def __init__(self, style, gender, fav_color):
        pass
        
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
