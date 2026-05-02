
import math

def integrate(a, b, n, func, mode = "midpoint", cache = {}):

    k = 1
    subints = []

    sample_points = []

    width = (b - a) / n

    total = 0

    
    if mode == "simpson":
        for i in range(0, n + 1):
            x = a + (i * width)
            x_key = round(x, 12)
            if not x_key in cache: 
                cache[x_key] = func(x)
            cache_f = cache.get(x_key, None)
            if i == 0:
                sample = cache_f
            elif i == n:
                sample = cache_f
            elif i % 2 != 0:
                sample = 4 * cache_f
            elif i % 2 == 0:
                sample = 2 * cache_f
            total += sample
    elif mode == "trapezoid":
        for i in range(0, n + 1):
            x = a + (i * width)
            x_key = round(x, 12)
            if not x_key in cache: 
                cache[x_key] = func(x)
            cache_f = cache.get(x_key, None)
            if i == 0:
                sample = cache_f
            elif i == n:
                sample = cache_f
            else:
                sample = 2 * cache_f
            total += sample
    else:
        for i in range(k, n + 1):
            left = a + (i - 1) * width
            right = a + i * width
            mid_point = ((left + right) / 2)
            subints.append([left, right])
            left_key = round(left, 12)
            right_key = round(right, 12)
            midpoint_key = round(mid_point, 12)
            if not left_key in cache:
                cache[left_key] = func(left)
            cache_f_left = cache.get(left_key, None)
            if not right_key in cache:
                cache[right_key] = func(right)
            cache_f_right = cache.get(right_key, None)
            if not midpoint_key in cache:
                cache[midpoint_key] = func(mid_point)
            cache_f_midpoint = cache.get(midpoint_key, None)
            if mode == "midpoint":
                sample = cache_f_midpoint
                sample_points.append(cache_f_midpoint)
            elif mode == "left":
                sample = cache_f_left
                sample_points.append(cache_f_left)
            elif mode == "right":
                sample = cache_f_right
                sample_points.append(cache_f_right)
            else:
                raise ValueError("mode must be left, right, or midpoint")
            total += sample

    # print(f"subints: {subints}")
    # print(f"sample points: {sample_points}")

    if mode == "simpson":
        if n % 2 != 0:
            raise ValueError("n must be even for Simpson's rule")
        return total * width * (1/3)
    elif mode == "trapezoid":
        return total * width * (1/2)
    else:
        return total * width


def recursive_integrate(a, b, n, func, mode="midpoint"):

    area = 0
    stack = []
    tolerance = 0.00001

    cache = {}

    # stack.append(integrate(a, b, n, func, mode))
    stack.append((a, b, n, func, mode))

    while stack:
        params = stack.pop()
        a = params[0]
        b = params[1]
        n = params[2]
        func = params[3]
        mode= params[4]

        mid = (a + b) / 2
         
        whole = integrate(a, b, n, func, mode, cache=cache)
        left = integrate(a, mid, n, func, mode, cache=cache)
        right = integrate(mid, b, n, func, mode, cache=cache)

        if abs(whole - (left + right)) > tolerance:
            stack.append((a, mid, n, func, mode))
            stack.append((mid, b, n, func, mode))
        else:
            area += left + right

    return area
        







modes = ["left", "right", "midpoint", "trapezoid", "simpson"]

funcs = [
    # 1. Smooth baseline (exact = 1/3)
    lambda x: x**2,

    # 2. Log-type (exact = 0.5 * ln(3))
    lambda x: 1 / (2*x + 1),

    # 3. Convex exponential (no simple closed form)
    lambda x: math.exp(x**2),

    # 4. Sharp spike (tests adaptivity)
    lambda x: math.exp(-1000*(x - 0.5)**2),

    # 5. Rapid oscillation (exact = (1 - cos(100))/100)
    lambda x: math.sin(100*x),

    # 6. Corner (non-smooth point)
    lambda x: abs(x - 0.5),

    # 7. Steep near boundary
    lambda x: 1 / (x + 0.01),
]

# for f in funcs:
#     # print(f"func: {f}")
#     area = recursive_integrate(a=0, b=1, n=10, func = f, mode="simpson")
#     print(f"area: {area}")

func = lambda x: x * math.exp(x**2)

for m in modes:
    print(f"mode: {m}")
    area = recursive_integrate(a=0, b=2, n=10, func = func, mode=m)
    print(f"area: {area}")

# area = recursive_integrate(a=0, b=2, n=10, func = func, mode="simpson")
# # area = integrate(a=0, b=2, n=100, func = func, mode="midpoint")
# print(f"area: {area}")
