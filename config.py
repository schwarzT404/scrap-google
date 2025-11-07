import os
from pathlib import Path
from dataclasses import dataclass
from typing import Optional

def charger_env():
    env_path = Path(__file__).parent / '.env'
    if env_path.exists():
        with open(env_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip()

charger_env()

@dataclass
class APIConfig:
    serpapi_key: Optional[str] = None
    google_api_key: Optional[str] = None
    google_cse_id: Optional[str] = None
    scraper_api_key: Optional[str] = None
    
    def __post_init__(self):
        self.serpapi_key = os.getenv('SERPAPI_KEY')
        self.google_api_key = os.getenv('GOOGLE_API_KEY')
        self.google_cse_id = os.getenv('GOOGLE_CSE_ID')
        self.scraper_api_key = os.getenv('SCRAPER_API_KEY')
    
    def a_une_cle_valide(self) -> bool:
        return bool(
            self.serpapi_key or 
            (self.google_api_key and self.google_cse_id) or
            self.scraper_api_key
        )
    
    def get_api_disponible(self) -> str:
        if self.serpapi_key:
            return "SerpAPI"
        elif self.google_api_key and self.google_cse_id:
            return "Google Custom Search"
        elif self.scraper_api_key:
            return "ScraperAPI"
        return "Aucune"

@dataclass
class ScrapingConfig:
    user_agent: str = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    request_timeout: int = 10
    rate_limit_delay: int = 2
    max_retries: int = 3
    
    def __post_init__(self):
        self.user_agent = os.getenv('USER_AGENT', self.user_agent)
        self.request_timeout = int(os.getenv('REQUEST_TIMEOUT', self.request_timeout))
        self.rate_limit_delay = int(os.getenv('RATE_LIMIT_DELAY', self.rate_limit_delay))
        self.max_retries = int(os.getenv('MAX_RETRIES', self.max_retries))

@dataclass
class AppConfig:
    log_level: str = "INFO"
    output_format: str = "json"
    report_format: str = "txt"
    donnees_api_file: str = "donnees_api.json"
    donnees_scraping_file: str = "donnees_scraping.json"
    comparaisons_file: str = "comparaisons.json"
    rapport_file: str = "document.txt"
    
    def __post_init__(self):
        self.log_level = os.getenv('LOG_LEVEL', self.log_level)
        self.output_format = os.getenv('OUTPUT_FORMAT', self.output_format)
        self.report_format = os.getenv('REPORT_FORMAT', self.report_format)

class Config:
    def __init__(self):
        self.api = APIConfig()
        self.scraping = ScrapingConfig()
        self.app = AppConfig()
    
    def afficher_status(self):
        print("Configuration actuelle :")
        print("-" * 60)
        print(f"API disponible : {self.api.get_api_disponible()}")
        print(f"User Agent : {self.scraping.user_agent[:50]}...")
        print(f"Timeout : {self.scraping.request_timeout}s")
        print(f"Délai entre requêtes : {self.scraping.rate_limit_delay}s")
        print(f"Niveau de log : {self.app.log_level}")
        print("-" * 60)

config = Config()

if __name__ == "__main__":
    print("=" * 60)
    print("TEST DE LA CONFIGURATION")
    print("=" * 60)
    print()
    config.afficher_status()
    print()
    
    if config.api.a_une_cle_valide():
        print("✓ Au moins une API est configurée")
    else:
        print("✗ Aucune API configurée")
        print("  → Créez un fichier .env à partir de .env.example")
        print("  → Ajoutez vos clés API")

