# A quick little function I wrote up, that returns the second order taylor polynomial of a two variable function.
# You can also use it / alter it, to solve for critical points.

def secPolyCreator(F : str, a : float, b : float) -> str:
    F = SR(F)
    Fx = diff(F, x)
    Fxx = diff(Fx, x)
    Fy = diff(F, y)
    Fyy = diff(Fy, y)
    Fxy = diff(Fx, y)
    Fyx = diff(Fy, x)
    if factor(Fxy) != factor(Fyx):
        return "Given function is not continous around ring (Clairauts Theorem)."
    Fab = F.substitute({x:a},{y:b})
    Fxab = Fx.substitute({x:a},{y:b})
    Fxxab = Fxx.substitute({x:a},{y:b})
    Fyab = Fy.substitute({x:a},{y:b})
    Fyyab = Fyy.substitute({x:a},{y:b})
    Fxyab = Fxy.substitute({x:a},{y:b})
    secondOrderTaylorPolynomial = Fab + Fxab*x + Fyab*y + (1/2)*(Fxxab*x^2 + Fyyab*y^2) + Fxyab*x*y
    return factor(secondOrderTaylorPolynomial)
