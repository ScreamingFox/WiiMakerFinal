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