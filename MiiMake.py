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


#MII MAKER CLASS

class Mii:
    def __init__(self, name, gender, fav_color, color):
        self.name = name
        self.gender = gender
        self.fav_color = fav_color
        self.color = color

        self.head = None
        self.hair = None
        self.eyebrows = None
        self.mouth = None
        self.glasses = None
        self.mustache = None
        self.beard = None
        self.body = None


def load_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def rows_for(rows, part_name):
    result = []
    for row in rows:
        if row['part'] == part_name:
            result.append(row)
    return result


def make_head(row):
    return Head(row['shape'], row["color"])

def make_hair(row):
    return Hair(row['shape'], row["color"])

def make_eyebrows(row):
    return Eyebrows(row["styke"], row["color"])

def make_eyes(row):
    return Eyes(row['style'], row['color'])

def make_mouth(row):
    return Mouth(row["style"])

def make_glasses(row):
    return Mouth(row['style'])

def make_mustache(row):
    return Mustache(row['style'], row['color'])

def make_beard(row):
    return Beard(row['style'], row['color'])

def make_body(row):
    return Body(int(row['height']), int(row['weight']))



def choose(rows, part_name, make_function, allow_none=False):
    options = rows_for(rows, part_name)




