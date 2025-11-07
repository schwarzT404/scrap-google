import logging
import sys
from datetime import datetime
from pathlib import Path
from config import config

class Logger:
    def __init__(self, nom: str = "WebScraping"):
        self.nom = nom
        self.logger = self._configurer_logger()
    
    def _configurer_logger(self):
        logger = logging.getLogger(self.nom)
        logger.setLevel(getattr(logging, config.app.log_level))
        
        if logger.handlers:
            return logger
        
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
        
        log_dir = Path(__file__).parent / "logs"
        log_dir.mkdir(exist_ok=True)
        
        log_file = log_dir / f"scraping_{datetime.now().strftime('%Y%m%d')}.log"
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
        
        return logger
    
    def info(self, message: str):
        self.logger.info(message)
    
    def debug(self, message: str):
        self.logger.debug(message)
    
    def warning(self, message: str):
        self.logger.warning(message)
    
    def error(self, message: str):
        self.logger.error(message)
    
    def success(self, message: str):
        self.logger.info(f"✓ {message}")
    
    def echec(self, message: str):
        self.logger.error(f"✗ {message}")

logger = Logger()

if __name__ == "__main__":
    print("Test du système de logging...")
    logger.info("Message d'information")
    logger.debug("Message de debug")
    logger.warning("Message d'avertissement")
    logger.error("Message d'erreur")
    logger.success("Opération réussie")
    logger.echec("Opération échouée")
    print("\nLogs enregistrés dans le dossier 'logs/'")
