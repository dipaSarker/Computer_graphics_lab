import math
import matplotlib.pyplot as plt


def draw(x, y, color, label):
    """Draw polygon by connecting vertices"""
    xs = x + [x[0]]  # Close the polygon
    ys = y + [y[0]]
    plt.plot(xs, ys, color=color, linewidth=2, label=label)


def translate(x, y, tx, ty):
    """Apply 2D translation to polygon vertices"""
    for i in range(len(x)):
        x[i] += tx
        y[i] += ty


def rotate(x, y, angle, xp, yp):
    """Apply 2D rotation to polygon vertices about a pivot point (xp, yp)"""
    radian = math.radians(angle)
    cos_term = math.cos(radian)
    sin_term = math.sin(radian)
    for i in range(len(x)):
        x_shift = x[i] - xp
        y_shift = y[i] - yp
        x[i] = xp + (x_shift * cos_term) - (y_shift * sin_term)
        y[i] = yp + (x_shift * sin_term) + (y_shift * cos_term)


def scale(x, y, sx, sy, fx, fy):
    """Apply 2D scaling to polygon vertices about a fixed point (fx, fy)"""
    for i in range(len(x)):
        x[i] = fx + (x[i] - fx) * sx
        y[i] = fy + (y[i] - fy) * sy


def main():
    # Input section
    n = int(input("Enter number of vertices: "))
    x = []
    y = []

    print("Enter vertex coordinates (x y):")
    for _ in range(n):
        xi, yi = map(float, input().split())
        x.append(xi)
        y.append(yi)

    # Translation inputs
    tx, ty = map(float, input("Enter translation factors (tx ty): ").split())

    # Rotation inputs
    angle = float(input("Enter rotation angle (degrees): "))
    xp, yp = map(float, input("Enter pivot point for rotation (xp yp): ").split())

    # Scaling inputs
    sx, sy = map(float, input("Enter scaling factors (sx sy): ").split())
    fx, fy = map(float, input("Enter fixed point for scaling (fx fy): ").split())

    # Setup matplotlib
    plt.figure(figsize=(10, 8))
    plt.gca().set_facecolor('white')
    plt.gca().invert_yaxis()
    plt.axis('equal')

    # Original polygon
    draw(x.copy(), y.copy(), color='black', label='Original Polygon')

    # Translation
    x_trans = x.copy()
    y_trans = y.copy()
    translate(x_trans, y_trans, tx, ty)
    draw(x_trans, y_trans, color='blue', label='After Translation')

    # Rotation (on translated polygon)
    x_rot = x_trans.copy()
    y_rot = y_trans.copy()
    rotate(x_rot, y_rot, angle, xp, yp)
    draw(x_rot, y_rot, color='green', label='After Rotation')

    # Scaling (on rotated polygon)
    x_scaled = x_rot.copy()
    y_scaled = y_rot.copy()
    scale(x_scaled, y_scaled, sx, sy, fx, fy)
    draw(x_scaled, y_scaled, color='red', label='After Scaling')

    plt.legend()
    plt.title('2D Polygon Translation, Rotation, and Scaling Simulation')
    plt.show()


if __name__ == "__main__":
    main()
