import re
from typing import Any, Optional

def normaliser_nombre_telechargements(valeur: str) -> Optional[int]:
    if not valeur or valeur == "N/A":
        return None
    
    valeur = str(valeur).upper().replace(',', '').replace(' ', '').replace('+', '')
    
    try:
        multiplicateurs = {'K': 1_000, 'M': 1_000_000, 'B': 1_000_000_000}
        
        for suffixe, mult in multiplicateurs.items():
            if suffixe in valeur:
                nombre = float(valeur.replace(suffixe, ''))
                return int(nombre * mult)
        
        return int(float(valeur))
    except (ValueError, TypeError):
        return None

def normaliser_note(valeur: Any) -> Optional[float]:
    if valeur is None or valeur == "N/A":
        return None
    
    try:
        note = float(valeur)
        if 0 <= note <= 5:
            return round(note, 1)
        return None
    except (ValueError, TypeError):
        return None

def nettoyer_texte(texte: str, max_length: Optional[int] = None) -> str:
    if not texte or texte == "N/A":
        return "N/A"
    
    texte = str(texte).strip()
    texte = re.sub(r'\s+', ' ', texte)
    texte = re.sub(r'[\n\r\t]+', ' ', texte)
    
    if max_length and len(texte) > max_length:
        texte = texte[:max_length-3] + "..."
    
    return texte

def extraire_categorie_principale(categories: Any) -> str:
    if not categories or categories == "N/A":
        return "Uncategorized"
    
    if isinstance(categories, list):
        return str(categories[0]) if categories else "Uncategorized"
    
    return str(categories).split(',')[0].strip()

def formater_nombre_pour_affichage(nombre: Optional[int]) -> str:
    if nombre is None:
        return "N/A"
    
    try:
        return f"{int(nombre):,}".replace(',', ' ')
    except (ValueError, TypeError):
        return "N/A"

def calculer_score_qualite(app_data: dict) -> float:
    score = 0
    champs_requis = ['titre', 'developpeur', 'note_moyenne', 'nombre_telechargements', 'categorie']
    
    for champ in champs_requis:
        valeur = app_data.get(champ)
        if valeur and valeur != "N/A":
            score += 1
    
    return score / len(champs_requis)

def valider_donnees_application(app_data: dict) -> tuple[bool, list]:
    erreurs = []
    
    champs_obligatoires = ['titre', 'developpeur']
    for champ in champs_obligatoires:
        if not app_data.get(champ) or app_data.get(champ) == "N/A":
            erreurs.append(f"Champ obligatoire manquant: {champ}")
    
    note = app_data.get('note_moyenne')
    if note and note != "N/A":
        try:
            note_float = float(note)
            if not (0 <= note_float <= 5):
                erreurs.append(f"Note invalide: {note} (doit être entre 0 et 5)")
        except (ValueError, TypeError):
            erreurs.append(f"Note invalide: {note} (format incorrect)")
    
    return len(erreurs) == 0, erreurs
