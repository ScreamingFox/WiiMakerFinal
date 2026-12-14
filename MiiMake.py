import csv;

#MII MAKER CLASS

def int_or(value, defalut=0):
    try:
        return int(value)
    except (TypeError, ValueError):
        return defalut

def boot_or(value, default=False):
    if value in (None, ''):
        return default
    return str(value).strip.lower() in ('true', '1', 'yes', 'y')

def none_if_blank(value):
    return value if value not in (None, "") else None





class Mii:
    def __init__(self, name, gender=None, fav_color=None, color=None):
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


class Head(Mii):
    def __init__(self, shape, blush, wrinkle):
        self.shape = shape
        self.blush = blush
        self.wrinkle = wrinkle
    
    def __str__(self):
        return f"{self.shape} (blush: {self.blush}, wrinkle: {self.wrinkle})"
    
class Hair(Mii):
    def __init__(self, color, shape=None, flipped=False):
        self.color = color
        self.shape = shape
        self.flipped = flipped

    def __str__(self):
        return f"{self.shape} ({self.color})"
    

class Eyebrows(Hair):
    def __init__(self, shape, height, separation, rotation, size, thickness, color):
        super.__init__(color)
        self.shape = shape
        self.height = height
        self.separation = separation
        self.rotation = rotation
        self.size = size
        self.thickness = thickness


    def __str__(self):
        return f"{self.shape} ({self.color})"

class FacialHair(Hair):
    def __init__(self, color):
        super().__init__(color)

class Mustache(FacialHair):
    def __init__(self, style, color, height, size):
        super().__init__(color)
        self.style = style
        self.height = height
        self.size = size


    def __str__(self):
        return f"{self.style} ({self.color})"

        
class Beard(FacialHair):
    def __init__(self, style, color):
        super().__init__(color)
        self.style = style

    def __str__(self):
        return f"{self.style} ({self.color})"

class Glasses(Mii):
    def __init__(self, style, height, fav_color, size):
        super().__init__(fav_color)
        self.style = style
        self.height = height
        self.size = size

    def __str__(self):
        return f"{self.style} ({self.fav_color})"

class Eyes(Mii):
    def __init__(self, style, color, height, separation, rotation, size, thickness):
        self.style = style
        self.color = color
        self.height = height
        self.separation = separation
        self.rotation = rotation
        self.size = size
        self.thickness = thickness

    def __str__(self):
        return f"{self.style} ({self.color})"
    
class Nose(Mii):
    def __init__(self, style, color, height, size):
        super().__init__(color)
        self.style = style
        self.height = height
        self.size = size

    def __str__(self):
        return f"{self.style} ({self.color})"
    
class Mouth(Mii):
    def __init__(self, style, height, size, thickness):
        self.style = style
        self.height = height
        self.size = size
        self.thickness = thickness

    def __str__(self):
        return self.style
    
class Body(Mii):
    def __init__(self, height, weight):
        self.height = height
        self.weight = weight

    def __str__(self):
        return f"height: {self.height}, weight: {self.weight}"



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
    return Eyebrows(row["style"], row["color"])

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
    if len(options) == 0:
        print("  (no options for " + part_name + ")")
        return None

    print()
    print(part_name.upper())
    for i in range(len(options)):
        row = options[i]
        label = row.get("style") or row.get("shape") or "?"
        print("  " + str(i + 1) + ". " + label)
    if allow_none:
        print("  0. (none)")

    while True:
        answer = input("Pick " + part_name + ": ")
        try:
            number = int(answer)
        except ValueError:
            print("  Please type a number.")
            continue

        if number == 0 and allow_none:
            return None
        if 1 <= number <= len(options):
            row = options[number - 1]
            return make_function(row)

        print("  Not a valid choice.")

def build_mii(path):
    rows = load_rows(path)

    name = input("What is the Mii's name? ")
    mii = Mii(name)

    mii.head     = choose(rows, "head", make_head)
    mii.hair     = choose(rows, "hair", make_hair)
    mii.eyebrows = choose(rows, "eyebrows", make_eyebrows)
    mii.mouth    = choose(rows, "mouth", make_mouth)
    mii.glasses  = choose(rows, "glasses", make_glasses,  allow_none=True)
    mii.mustache = choose(rows, "mustache", make_mustache, allow_none=True)
    mii.beard    = choose(rows, "beard", make_beard,    allow_none=True)
    mii.body     = choose(rows, "body", make_body)
    return mii


def show_mii(mii):
    print('Mii name:', mii.name)
    print('Head', mii.head)
    print('Hair', mii.hair)
    print('Eyebrows', mii.eyebrows)
    print('mouth', mii.mouth)
    print('Glasses', mii.glasses)
    print('Mustache', mii.mustache)
    print('Beard', mii.beard)
    print('Body', mii.body)



mii = build_mii('MiiData.csv')
show_mii(mii)