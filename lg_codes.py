"""Codes NEC LG. Un * dans le libellé = variable selon le modèle."""
CODES = {
    "Power": 0x08, "Veille*": 0xC5,
    "Vol +": 0x02, "Vol -": 0x03, "Muet": 0x09, "CH +": 0x00, "CH -": 0x01,
    "Haut": 0x40, "Bas": 0x41, "Gauche": 0x07, "Droite": 0x06, "OK": 0x44,
    "Retour": 0x28, "Accueil*": 0x7C, "Menu": 0x43,
    **{str(n): 0x10 + n for n in range(10)},
    "Source": 0x0B, "TV*": 0xD6, "AV*": 0x5A, "HDMI 1*": 0xCE, "HDMI 2*": 0xCC,
    "Lecture*": 0xB0, "Pause*": 0xBA, "Stop*": 0xB1, "Ret. rapide*": 0x8F, "Av. rapide*": 0x8E,
}

# Rangées affichées ; None = case vide
LAYOUT = [
    ["Power", None, "Veille*"],
    ["Vol +", "Source", "CH +"],
    ["Vol -", "Muet", "CH -"],
    [None, "Haut", None], ["Gauche", "OK", "Droite"], [None, "Bas", None],
    ["Retour", "Accueil*", "Menu"],
    ["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"], [None, "0", None],
    ["TV*", "AV*"], ["HDMI 1*", "HDMI 2*"],
    ["Lecture*", "Pause*", "Stop*"], ["Ret. rapide*", "Av. rapide*"],
]

# Ajouter un profil ici : adresse NEC, codes remplacés, codes courants seuls
PROFILES = {
    "LG standard": {"address": 0x04, "overrides": {}, "common_only": False},
    "LG prudent": {"address": 0x04, "overrides": {}, "common_only": True},
}

def code_for(key, profile):
    p = PROFILES[profile]
    if key in p["overrides"]:
        return p["overrides"][key]
    if p["common_only"] and key.endswith("*"):
        return None
    return CODES[key]
