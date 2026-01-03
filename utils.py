def kubus(s):
    volume = s ** 3
    luas = 6 * s * s
    return volume, luas

def balok(p, l, t):
    volume = p * l * t
    luas = 2 * (p*l + p*t + l*t)
    return volume, luas

def kerucut(r, t):
    volume = (1/3) * math.pi * r * r * t
    return volume

def tabung(r, t):
    volume = math.pi * r * r * t
    return volume

def bola(r):
    volume = (4/3) * math.pi * r ** 3
    return volume

def limas_segiempat(s, t):
    volume = (1/3) * s * s * t
    return volume

def limas_segitiga(luas_alas, t):
    volume = (1/3) * luas_alas * t
    return volume

def limas_belahketupat(luas_alas, t):
    volume = (1/3) * luas_alas * t
    return volume

def limas_trapesium(luas_alas, t):
    volume = (1/3) * luas_alas * t
    return volume

def prisma_segitiga(luas_alas, t):
    volume = luas_alas * t
    return volume