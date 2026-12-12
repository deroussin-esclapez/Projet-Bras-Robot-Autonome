# Test d'un moteur Feetech STS3215 via la carte FE-URT-2
import serial, time, sys

PORT = sys.argv[1] if len(sys.argv) > 1 else "/dev/ttyACM0"
ser = serial.Serial(PORT, 1000000, timeout=0.05)   # 1 Mbit/s = vitesse par défaut

def paquet(id_, instr, params=()):
    corps = [id_, len(params) + 2, instr, *params]
    chk = (~sum(corps)) & 0xFF
    return bytes([0xFF, 0xFF, *corps, chk])

def echange(id_, instr, params=()):
    """Envoie une instruction et renvoie les données de la réponse (ou None)."""
    ser.reset_input_buffer()
    ser.write(paquet(id_, instr, params))
    rep = ser.read(64)
    debut = rep.rfind(bytes([0xFF, 0xFF, id_]))    # dernière trame = la réponse
    if debut < 0 or len(rep) < debut + 6:
        return None
    longueur = rep[debut + 3]
    return rep[debut + 5: debut + 3 + longueur]

def ping(id_):
    return echange(id_, 0x01) is not None

def lire_position(id_):
    d = echange(id_, 0x02, (56, 2))                # registre 56 = position actuelle
    return d[0] | (d[1] << 8) if d and len(d) == 2 else None

def couple(id_, actif):
    echange(id_, 0x03, (40, 1 if actif else 0))    # registre 40 = couple on/off

def aller_a(id_, pos, vitesse=400):
    pos = max(0, min(4095, pos))
    echange(id_, 0x03, (42, pos & 0xFF, pos >> 8, 0, 0, vitesse & 0xFF, vitesse >> 8))

# --- 1) Recherche des moteurs ---
print("Recherche des moteurs sur", PORT, "...")
trouves = [i for i in range(0, 21) if ping(i)]
if not trouves:
    print("Aucun moteur trouvé : vérifie l'alimentation, le câble et le port.")
    sys.exit()
print("Moteur(s) trouvé(s), ID :", trouves)

# --- 2) Petit mouvement de test (environ ±17°) ---
ID = trouves[0]
depart = lire_position(ID)
print("Position de départ :", depart, "(0 à 4095 pour un tour)")

couple(ID, True)
for cible in (depart + 200, depart - 200, depart):
    print("-> vers", cible)
    aller_a(ID, cible)
    time.sleep(1.5)
    print("   position lue :", lire_position(ID))

couple(ID, False)
ser.close()
print("Test terminé.")
