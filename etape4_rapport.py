import json
from datetime import datetime
from config import config

def charger_donnees(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return []

def generer_rapport(comparaisons, filename=None):
    if filename is None:
        filename = config.app.rapport_file
    
    donnees_api = charger_donnees(config.app.donnees_api_file)
    donnees_scraping = charger_donnees(config.app.donnees_scraping_file)
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("="*80 + "\n")
        f.write("RAPPORT : COMPARAISON API vs SCRAPING\n")
        f.write("="*80 + "\n\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        f.write("RÉSUMÉ\n")
        f.write("-"*80 + "\n")
        f.write(f"Applications API: {len(donnees_api)}\n")
        f.write(f"Applications scraping: {len(donnees_scraping)}\n")
        f.write(f"Comparaisons: {len(comparaisons)}\n")
        
        scores = [c['score_similarite'] for c in comparaisons if c.get('score_similarite', 0) > 0]
        if scores:
            f.write(f"Score moyen: {sum(scores)/len(scores):.3f}\n")
        f.write("\n")
        
        f.write("MÉTHODOLOGIE\n")
        f.write("-"*80 + "\n")
        f.write("Étape 1: Collecte via API (SerpAPI/Google/ScraperAPI)\n")
        f.write("Étape 2: Scraping direct Google Play Store\n")
        f.write("Étape 3: Comparaison par similarité titre+développeur\n")
        f.write("Étape 4: Génération du rapport\n\n")
        
        f.write("COMPARAISONS DÉTAILLÉES\n")
        f.write("-"*80 + "\n")
        for i, comp in enumerate(comparaisons[:10], 1):
            f.write(f"\n{i}. {comp.get('titre_api', 'N/A')}\n")
            f.write(f"   Score: {comp.get('score_similarite', 0):.3f}\n")
            if comp.get('donnees_scraping'):
                f.write(f"   Match: {comp.get('titre_scraping', 'N/A')}\n")
            else:
                f.write("   Match: Aucun\n")
        
        if len(comparaisons) > 10:
            f.write(f"\n... et {len(comparaisons)-10} autres\n")
        
        f.write("\n" + "="*80 + "\n")
        f.write("FIN DU RAPPORT\n")
        f.write("="*80 + "\n")
    
    print(f"✓ Rapport → {filename}")

if __name__ == "__main__":
    print("="*80)
    print("ÉTAPE 4 : RAPPORT")
    print("="*80)
    print(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    comparaisons = charger_donnees(config.app.comparaisons_file)
    
    if not comparaisons:
        print("✗ Comparaisons manquantes (étape 3)")
    else:
        print(f"✓ {len(comparaisons)} comparaisons\n")
        generer_rapport(comparaisons)
        
        print("\n" + "="*80)
        print("Étape 4 terminée")
        print("="*80)

