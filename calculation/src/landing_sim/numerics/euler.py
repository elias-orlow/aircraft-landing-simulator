# --- this module can solve differential equations using the euler method ---


def dgl_euler_solver(f, x0, y0, dt, n):
    x = x0
    y = y0
    result = [(x, y)]
    for i in range(n):
        y += dt * f(x, y)
        x += dt
        result.append((x, y))
    return result

def euler_step(f, z, dt):
    return z + dt * f(z)