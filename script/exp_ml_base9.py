from fractions import Fraction


def objetivo_lineal(x: Fraction, w_real: Fraction = Fraction(16, 9), b_real: Fraction = Fraction(36, 1)) -> Fraction:
    return w_real * x + b_real


def cuantizar_base9(val: Fraction, niveles: int = 9, escala: Fraction = Fraction(324, 1)) -> Fraction:
    """Proyecta un valor racional exacto sobre una grilla uniforme de `niveles` en `escala`."""
    paso = escala / Fraction(niveles, 1)
    idx = (val / paso).limit_denominator(10**6)
    # Redondeo exacto al entero más cercano usando divisiones exactas
    n = int((val * Fraction(niveles, 1) / escala) + Fraction(1, 2)) if val >= 0 else int((val * Fraction(niveles, 1) / escala) - Fraction(1, 2))
    return Fraction(n, 1) * paso


def simular_pasos(pasos: int = 12, lr: Fraction = Fraction(1, 9), usar_grilla_b9: bool = False):
    w = Fraction(0, 1)
    b = Fraction(0, 1)
    muestras = [
        (Fraction(1, 1), objetivo_lineal(Fraction(1, 1))),
        (Fraction(2, 1), objetivo_lineal(Fraction(2, 1))),
        (Fraction(3, 1), objetivo_lineal(Fraction(3, 1))),
        (Fraction(4, 1), objetivo_lineal(Fraction(4, 1))),
    ]

    historial = []
    for paso in range(1, pasos + 1):
        grad_w = Fraction(0, 1)
        grad_b = Fraction(0, 1)
        for x, y in muestras:
            pred = w * x + b
            err = pred - y
            grad_w += err * x
            grad_b += err
        m = Fraction(len(muestras), 1)
        w = w - lr * (grad_w / m)
        b = b - lr * (grad_b / m)

        if usar_grilla_b9:
            w = cuantizar_base9(w, niveles=9, escala=Fraction(9, 1))
            b = cuantizar_base9(b, niveles=81, escala=Fraction(324, 1))

        ecm = sum(((w * x + b) - y) ** 2 for x, y in muestras) / m
        historial.append((paso, w, b, ecm))
    return historial


if __name__ == "__main__":
    print("=== SIN GRILLA BASE 9 (lr = 1/9, Fraction exacto) ===")
    for paso, w, b, ecm in simular_pasos(pasos=10, lr=Fraction(1, 9), usar_grilla_b9=False):
        print(f"paso {paso:2d}: w={str(w):12s} b={str(b):12s} ecm={ecm}")

    print("\n=== CON PROYECCION GRILLA BASE 9 ===")
    for paso, w, b, ecm in simular_pasos(pasos=10, lr=Fraction(1, 9), usar_grilla_b9=True):
        print(f"paso {paso:2d}: w={str(w):12s} b={str(b):12s} ecm={ecm}")