from collections import Counter


def test_carte_haute():
    ma_main = [
        Carte("As", "coeur"),
        Carte("Valet", "carreau"),
        Carte("Roi", "trefle"),
        Carte("3", "coeur"),
        Carte("5", "pique"),

    ]
    assert main_poker(ma_main) == "Carte haute "
   
    
    
class Carte:
        def __init__(self, valeur: str, couleur: str):
            self.valeur = valeur
            self.couleur = couleur
    
    
def main_poker(main: list[Carte]):
    valeurs = [carte.valeur for carte in main]
    compteur = Counter(valeurs).most_common(1)
    if compteur[0][1] == 2: 
            return "Paire "
    elif compteur[0][1] == 3:   
            return "Full "
    elif compteur[0][1] == 4:
            return "Carré "
    
    return "Carte haute "
    



def test_full():
    ma_main = [
        Carte("As", "coeur"),
        Carte("As", "carreau"),
        Carte("As", "trefle"),
        Carte("3", "coeur"),
        Carte("3", "pique"),

    ]
    assert main_poker(ma_main) == "Full "