# Projet Comparaison API vs Scraping

Comparaison des données Google Play Store obtenues via API et scraping.

## Installation

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Configuration (optionnel)

Créer `.env` avec une clé API (gratuite) :

```env
SERPAPI_KEY=votre_cle
```

Inscription : https://serpapi.com/users/sign_up (100 requêtes/mois gratuites)

**Le projet fonctionne sans API** (données simulées).

## Utilisation

### Exécution complète

```bash
python main.py
```

### Par étape

```bash
python etape1_collecte_api.py
python etape2_scraping.py
python etape3_comparaison.py
python etape4_rapport.py
```

## Résultats

- `donnees_api.json` : Données API
- `donnees_scraping.json` : Données scraping
- `comparaisons.json` : Comparaisons
- `document.txt` : Rapport final

## Structure

- `config.py` : Configuration centralisée
- `logger.py` : Système de logs
- `api_client.py` : Client API multi-sources
- `utils.py` : Utilitaires
- `etape1_collecte_api.py` : Collecte API
- `etape2_scraping.py` : Scraping web
- `etape3_comparaison.py` : Comparaison
- `etape4_rapport.py` : Génération rapport
- `main.py` : Exécution complète

## API supportées

- **SerpAPI** (100/mois) - Recommandé
- **Google Custom Search** (100/jour)
- **ScraperAPI** (1000/mois)

Voir `.env.example` pour la configuration.
