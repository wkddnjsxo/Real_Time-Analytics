import time

# 영역 설정
x1, x2, y1, y2 = -1.8, 1.8, -1.8, 1.8

# Julia 상수 c
c_real, c_imag = -0.62772, -0.42193

def calculate_julia_set (maxiter, zs, cs):
    """Calculate output list using Julia update rule"""
    output = [0] * len(zs)
    for i in range(len(zs)):
        n = 0
        z = zs[i]
        c = cs[i]
        while abs(z) < 2 and n < maxiter:
            z = z * z + c
            n += 1
        #end while
        output[i] = n
    #end for
    return output

def build_julia_set(desired_width, max_iterations):
    """Create a list of complex coordinates (zs) and complex parameters (cs), build Julia set"""
    x_step = (x2 - x1) / desired_width
    y_step = (y1 - y2) / desired_width
    x = []
    y = []
    ycoord = y2
    while ycoord > y1:
        y.append(ycoord)
        ycoord += y_step
    xcoord = x1
    while xcoord < x2:
        x.append(xcoord)
        xcoord += x_step
    zs = []
    cs = []
    for ycoord in y:
        for xcoord in x:
            zs.append(complex(xcoord, ycoord))
            cs.append(complex(c_real, c_imag))
    print("Length of x:", len(x))
    print("Total elements:", len(zs))
    start_time = time.time()
    output = calculate_julia_set(max_iterations, zs, cs)
    end_time = time.time()
    secs = end_time - start_time
    print(calculate_julia_set.__name__ + " took", secs, "seconds")
    return output


output = build_julia_set(desired_width=1000, max_iterations=300)

