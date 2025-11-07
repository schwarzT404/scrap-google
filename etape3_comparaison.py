import json
from datetime import datetime
from difflib import SequenceMatcher
from config import config

def charger_donnees(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"✗ {filename} non trouvé")
        return []

def normaliser_texte(texte):
    if not texte or texte == "N/A":
        return ""
    return str(texte).lower().strip()

def calculer_similarite(texte1, texte2):
    t1 = normaliser_texte(texte1)
    t2 = normaliser_texte(texte2)
    
    if not t1 and not t2:
        return 1.0
    if not t1 or not t2:
        return 0.0
    
    return SequenceMatcher(None, t1, t2).ratio()

def trouver_app_similaire(app_api, apps_scraping):
    meilleur_score = 0
    meilleure_app = None
    
    for app_scraping in apps_scraping:
        score_titre = calculer_similarite(app_api.get("titre", ""), app_scraping.get("titre", ""))
        score_dev = calculer_similarite(app_api.get("developpeur", ""), app_scraping.get("developpeur", ""))
        score_total = 0.7 * score_titre + 0.3 * score_dev
        
        if score_total > meilleur_score:
            meilleur_score = score_total
            meilleure_app = app_scraping
    
    return meilleure_app, meilleur_score

def comparer_donnees(donnees_api, donnees_scraping):
    comparaisons = []
    
    print(f"  → Comparaison de {len(donnees_api)} apps API avec {len(donnees_scraping)} apps scrapées")
    
    for app_api in donnees_api:
        app_similaire, score = trouver_app_similaire(app_api, donnees_scraping)
        
        if app_similaire and score > 0.5:
            comparaisons.append({
                "titre_api": app_api.get("titre", "N/A"),
                "titre_scraping": app_similaire.get("titre", "N/A"),
                "score_similarite": round(score, 3),
                "donnees_api": app_api,
                "donnees_scraping": app_similaire
            })
        else:
            comparaisons.append({
                "titre_api": app_api.get("titre", "N/A"),
                "titre_scraping": "Aucune correspondance",
                "score_similarite": round(score, 3) if app_similaire else 0.0,
                "donnees_api": app_api,
                "donnees_scraping": None
            })
    
    return comparaisons

def sauvegarder_comparaisons(comparaisons, filename=None):
    if filename is None:
        filename = config.app.comparaisons_file
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(comparaisons, f, ensure_ascii=False, indent=2)
    
    print(f"✓ {len(comparaisons)} comparaisons → {filename}")

if __name__ == "__main__":
    print("="*80)
    print("ÉTAPE 3 : COMPARAISON")
    print("="*80)
    print(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    donnees_api = charger_donnees(config.app.donnees_api_file)
    donnees_scraping = charger_donnees(config.app.donnees_scraping_file)
    
    if not donnees_api:
        print("✗ Données API manquantes (étape 1)")
    elif not donnees_scraping:
        print("✗ Données scraping manquantes (étape 2)")
    else:
        print(f"✓ {len(donnees_api)} apps API")
        print(f"✓ {len(donnees_scraping)} apps scraping\n")
        
        comparaisons = comparer_donnees(donnees_api, donnees_scraping)
        
        scores = [c['score_similarite'] for c in comparaisons if c['score_similarite'] > 0]
        score_moyen = sum(scores) / len(scores) if scores else 0
        
        print(f"\nScore moyen: {score_moyen:.3f}")
        
        sauvegarder_comparaisons(comparaisons)
        
        print("\n" + "="*80)
        print("Étape 3 terminée")
        print("="*80)

