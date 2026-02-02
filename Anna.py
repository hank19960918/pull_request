import random
import math

def create_heart():
    heart = []
    chars = ["A", "n", "n", "a", "♡", "H", "a", "n", "k"]

    for y in range(12, -12, -1):
        line = ""
        for x in range(-30, 30):
            xx = x * 0.05
            yy = y * 0.12

            # Heart equation: (x^2 + y^2 - 1)^3 - x^2 y^3 <= 0
            a = (xx * xx + yy * yy - 1)
            inside = (a * a * a - (xx * xx) * (yy * yy * yy)) <= 0

            if inside:
                # Randomly fill heart area
                if random.random() < 0.90:
                    line += random.choice(chars)
                else:
                    line += " "
            else:
                line += " "

        heart.append(line)

    return heart

if __name__ == "__main__":
    for line in create_heart():
        print(line)
