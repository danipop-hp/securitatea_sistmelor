def invers_modular(a, n):
    """
    Calculează inversul modular al lui a modulo n.
    Este necesar pentru operația de 'împărțire' în aritmetica modulară.
    """
    a = a % n
    for x in range(1, n):
        if (a * x) % n == 1:
            return x
    return None


def adunare_puncte_ecc(P, Q, a, mod):
    """
    Adună două puncte P(x1, y1) și Q(x2, y2) pe o curbă eliptică y^2 = x^3 + ax + b.
    """
    # 1. Gestionarea punctului la infinit (O)
    if P is None: return Q
    if Q is None: return P

    x1, y1 = P
    x2, y2 = Q

    # 2. Dacă punctele sunt simetrice față de axa OX, rezultatul e punctul la infinit
    if x1 == x2 and (y1 + y2) % mod == 0:
        return None

        # 3. Calcularea pantei (m)
    if P != Q:
        # Formulă pentru puncte diferite: m = (y2 - y1) / (x2 - x1)
        numarator = (y2 - y1) % mod
        numitor = (x2 - x1) % mod
    else:
        # Formulă pentru dublarea punctului (P + P): m = (3x^2 + a) / 2y
        numarator = (3 * (x1 ** 2) + a) % mod
        numitor = (2 * y1) % mod

    inv_numitor = invers_modular(numitor, mod)
    if inv_numitor is None:
        return None  # Nu se poate calcula panta

    m = (numarator * inv_numitor) % mod

    # 4. Calcularea noilor coordonate R(x3, y3)
    x3 = (m ** 2 - x1 - x2) % mod
    y3 = (m * (x1 - x3) - y1) % mod

    return (x3, y3)


#  DATELE DIN TEMA
# Ecuația: y^2 = x^3 + 2x + 2 (mod 17) -> a=2, b=2
# Puncte: P(0, 6) și Q(1, 9)
a_coef = 2
p_modulo = 17
P = (0, 6)
Q = (1, 9)
# Executăm adunarea
R = adunare_puncte_ecc(P, Q, a_coef, p_modulo)
print("Rezultat: ")
print(f"Punctul P: {P}")
print(f"Punctul Q: {Q}")
print(f"Rezultatul P + Q pe curba eliptică este: {R}")