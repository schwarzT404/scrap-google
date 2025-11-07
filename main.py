import sys
import os
from datetime import datetime

from etape1_collecte_api import collecter_donnees_api, sauvegarder_donnees as sauvegarder_api
from etape2_scraping import scraper_google_play, sauvegarder_donnees as sauvegarder_scraping
from etape3_comparaison import charger_donnees, comparer_donnees, sauvegarder_comparaisons
from etape4_rapport import generer_rapport

def main():
    print("\n" + "="*80)
    print("PROJET : COMPARAISON API vs SCRAPING")
    print("="*80)
    print(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    print("ÉTAPE 1 : Collecte API")
    print("-"*80)
    apps_api = collecter_donnees_api("productivity apps", 20)
    if apps_api:
        sauvegarder_api(apps_api)
        print(f"✓ {len(apps_api)} apps API\n")
    else:
        print("✗ Échec étape 1\n")
        return
    
    print("ÉTAPE 2 : Scraping")
    print("-"*80)
    apps_scraping = scraper_google_play("productivity apps", 20)
    if apps_scraping:
        sauvegarder_scraping(apps_scraping)
        print(f"✓ {len(apps_scraping)} apps scraping\n")
    else:
        print("✗ Échec étape 2\n")
        return
    
    print("ÉTAPE 3 : Comparaison")
    print("-"*80)
    comparaisons = comparer_donnees(apps_api, apps_scraping)
    if comparaisons:
        sauvegarder_comparaisons(comparaisons)
        scores = [c['score_similarite'] for c in comparaisons if c['score_similarite'] > 0]
        score_moyen = sum(scores)/len(scores) if scores else 0
        print(f"✓ {len(comparaisons)} comparaisons (score: {score_moyen:.3f})\n")
    else:
        print("✗ Échec étape 3\n")
        return
    
    print("ÉTAPE 4 : Rapport")
    print("-"*80)
    generer_rapport(comparaisons)
    print("✓ Rapport généré\n")
    
    print("="*80)
    print("PROJET TERMINÉ")
    print("="*80)
    print("Fichiers générés:")
    print("  - donnees_api.json")
    print("  - donnees_scraping.json")
    print("  - comparaisons.json")
    print("  - document.txt (RAPPORT)")
    print("="*80 + "\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠ Interruption")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n✗ Erreur: {e}")
        sys.exit(1)

