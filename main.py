import math
def readinput():
    with open("D:\Projects\KLA22\Milestone1\Testcase3.txt", "r") as f:
        l = f.read()
    return l

def m1():
    l = readinput()
    l = l.split("\n")
    d = int(l[0].split(":")[1])
    angle = int(l[2].split(":")[1])
    pts = int(l[1].split(":")[1])

    angle = math.radians(angle)
    r = d/2
    x_s = -r*math.cos(angle)
    y_s = -r*math.sin(angle)
    s = d/(pts-1)
    points = []
    c = 0
    for i in range(pts):
        x = x_s+i*s*math.cos(angle)
        y = y_s+i*s*math.sin(angle)
        c += 1
        points.append((round(x,4), round(y,4)))
    print("no.of points:", c)
    return points




if __name__ == "__main__":
    pts = m1()
    with open("D:\Projects\KLA22\Milestone1\output.txt", "w") as f:
        for i in pts:
            f.write(str(i)+"\n")
