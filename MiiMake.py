import os
import csv;
import random
#MII MAKER CLASS

class Mii:
    def __init__(self, name, gender=None, fav_color=None, color=None):
        self.name = name
        self.gender = gender
        self.fav_color = fav_color
        self.color = color

        self.head = None
        self.hair = None
        self.eyebrows = None
        self.eyes = None
        self.nose = None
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
        super().__init__(color)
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
        self.style = style
        self.height = height
        self.fav_color = fav_color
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
        self.style = style
        self.color = color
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
    base_dir = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join(base_dir, path)
    with open(full_path, newline="") as f:
        raw = [row for row in csv.reader(f) if any(cell.strip() for cell in row)]

    parts = [
        "color",
        "hair",
        "head",
        "blush",
        "wrinkle",
        "skin_color",
        "eyes",
        "mouth",
        "glasses",
    ]
    rows = []
    for i in range(min(len(raw), len(parts))):
        for item in raw[i]:
            val = item.strip().strip("'")
            if val != "":
                rows.append({"part": parts[i], "shape": val, "style": val})
    return rows


def rows_for(rows, part_name):
    result = []
    for row in rows:
        if row['part'] == part_name:
            result.append(row)
    return result

def make_value(row):
    return row["style"]

def make_head(row):
    return Head(row['shape'], None, None)

def make_hair(row):
    return Hair(None, row["shape"], False)

def make_eyebrows(row):
    return Eyebrows(row["style"], 0, 0, 0, 0, 0, None)

def make_eyes(row):
    return Eyes(row['style'], None, 0, 0, 0, 0, 0)

def make_nose(row):
    return Nose(row['style'], None, 0, 0)

def make_mouth(row):
    return Mouth(row["style"], 0, 0, 0)

def make_glasses(row):
    return Mouth(row['style'], 0, None, 0)

def make_mustache(row):
    return Mustache(row['style'], None, 0, 0)

def make_beard(row):
    return Beard(row['style'], None)

def make_body(row):
    return Body(int(row['height']), int(row['weight']))

def pick_number(prompt, min_val=1, max_val=10):
    while True:
        try:
            val = int(input(f"{prompt} ({min_val}-{max_val}): "))
            if min_val <= val <= max_val:
                return val
            print(f"  Enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("  Please type a number.")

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
    gender = input("What is the Mii's gender? ")
    mii = Mii(name, gender)

    mii.fav_color = choose(rows, "color", make_value)
    mii.color = choose(rows, "skin_color", make_value)



    mii.head = choose(rows, "head", make_head)
    if mii.head:
        mii.head.blush = choose(rows, "blush", make_value)
        mii.head.wrinkle = choose(rows, "wrinkle", make_value)

    mii.hair = choose(rows, "hair", make_hair)
    if mii.hair:
        mii.hair.color = choose(rows, "color", make_value)
        flip = input("Flip hair? (y/n): ").strip().lower()
        mii.hair.flipped = flip == "y"
    mii.eyebrows = choose(rows, "eyebrows", make_eyebrows)
    mii.mouth    = choose(rows, "mouth",    make_mouth)
    mii.glasses = choose(rows, "glasses", make_glasses, allow_none=True)
    if mii.glasses:
        mii.glasses.fav_color = mii.fav_color
    mii.mustache = choose(rows, "mustache", make_mustache, allow_none=True)
    mii.beard    = choose(rows, "beard",    make_beard,    allow_none=True)
    mii.body     = choose(rows, "body",     make_body)
    return mii


def show_mii(mii):
    print()
    print('Mii name:', mii.name)
    print('Gender:', mii.gender)
    print('Favorite color:', mii.fav_color)
    print('Skin color:', mii.color)
    print('Head:', mii.head)
    print('Hair:', mii.hair, f"(flipped: {mii.hair.flipped})" if mii.hair else "")
    print('Mouth:', mii.mouth)
    print('Glasses:', mii.glasses)

mii = build_mii('MiiCustomzations.csv')
show_mii(mii)