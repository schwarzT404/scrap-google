# Changelog

## v2.0 - 2025-11-07

### Nettoyage et réorganisation

**Supprimé :**
- Fichiers de documentation redondants (5 fichiers .md/.txt)
- Anciens scripts (etape1_api_google_play.py, etape1_amelioree.py)
- Tous les commentaires et docstrings des scripts Python

**Renommé :**
- `etape1_amelioree.py` → `etape1_collecte_api.py`
- `etape2_scraping_brut.py` → `etape2_scraping.py`

**Structure finale :**
```
lab/
├── config.py (configuration centralisée)
├── logger.py (système de logs)
├── api_client.py (client API multi-sources)
├── utils.py (utilitaires)
├── etape1_collecte_api.py (collecte API)
├── etape2_scraping.py (scraping web)
├── etape3_comparaison.py (comparaison)
├── etape4_rapport.py (génération rapport)
├── main.py (exécution complète)
├── README.md (documentation principale)
├── requirements.txt (dépendances)
├── .env.example (template configuration)
├── .gitignore
└── setup.bat/sh (scripts d'installation)
```

**Résultat :**
- Code épuré sans commentaires
- 9 fichiers Python essentiels
- 1 documentation (README.md)
- Projet 100% fonctionnel

