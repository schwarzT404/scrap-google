import json
from datetime import datetime
from config import config
from logger import logger
from api_client import APIClient
import random

def generer_donnees_simulees(n=15):
    developpeurs = [
        "Google LLC", "Microsoft Corporation", "Adobe Inc", 
        "Dropbox Inc", "Evernote Corporation", "Notion Labs",
        "Asana Inc", "Trello Inc", "Todoist", "Slack Technologies"
    ]
    categories = ["Productivity", "Business", "Tools", "Utilities", "Office"]
    titres = [
        "Google Drive", "Microsoft Office", "Adobe Acrobat", "Dropbox", "Evernote",
        "Trello", "Asana", "Notion", "Todoist", "Any.do",
        "Slack", "Zoom", "Microsoft Teams", "Google Calendar", "OneNote"
    ]
    
    applications = []
    for i in range(n):
        app_data = {
            "titre": titres[i % len(titres)] if i < len(titres) else f"App Productivité {i+1}",
            "developpeur": random.choice(developpeurs),
            "note_moyenne": round(random.uniform(3.8, 4.9), 1),
            "nombre_telechargements": f"{random.randint(1000000, 100000000):,}+".replace(',', ' '),
            "categorie": random.choice(categories),
            "description_courte": f"Application de productivité professionnelle {i+1}",
            "source": "API_Simulee"
        }
        applications.append(app_data)
    
    return applications

def collecter_donnees_api(query="productivity apps", max_results=20):
    logger.info(f"Collecte pour: {query}")
    
    try:
        client = APIClient()
        
        if not client.api_type:
            logger.warning("Aucune API configurée")
            return generer_donnees_simulees(max_results)
        
        applications = client.collecter_applications(query, max_results)
        
        if applications:
            logger.success(f"{len(applications)} apps via {client.api_type.upper()}")
        else:
            logger.warning("Basculement vers données simulées")
            applications = generer_donnees_simulees(max_results)
        
        return applications
        
    except Exception as e:
        logger.error(f"Erreur: {e}")
        return generer_donnees_simulees(max_results)

def sauvegarder_donnees(applications, filename=None):
    if filename is None:
        filename = config.app.donnees_api_file
    
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(applications, f, ensure_ascii=False, indent=2)
        
        logger.success(f"{len(applications)} apps → {filename}")
        return True
    except Exception as e:
        logger.error(f"Erreur sauvegarde: {e}")
        return False

if __name__ == "__main__":
    print("="*80)
    print("ÉTAPE 1 : COLLECTE VIA API")
    print("="*80)
    print(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    applications = collecter_donnees_api("productivity apps", 20)
    
    if applications:
        print(f"\n✓ {len(applications)} applications collectées\n")
        
        for i, app in enumerate(applications[:3], 1):
            print(f"App {i}: {app['titre']} - {app['developpeur']} ({app['note_moyenne']})")
        
        sauvegarder_donnees(applications)
        print("\n" + "="*80)
        print("Étape 1 terminée")
        print("="*80)

