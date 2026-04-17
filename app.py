"""
Application Python propre avec logging et gestion d'erreurs
Compatible CI/CD (Bandit, Safety)
"""

import logging
import sys

# -------------------------
# CONFIGURATION LOGGING
# -------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("app.log", encoding="utf-8")
    ]
)

logger = logging.getLogger(__name__)


# -------------------------
# LOGIQUE MÉTIER
# -------------------------
def greet_user(name: str) -> str:
    """
    Retourne un message de bienvenue.
    """
    if not name:
        logger.warning("Nom vide fourni par l'utilisateur")
        return "Bonjour !"

    return f"Bonjour {name}, bienvenue dans le projet 🚀"


# -------------------------
# PROGRAMME PRINCIPAL
# -------------------------
def main():
    """
    Point d'entrée principal avec gestion d'erreurs.
    """
    try:
        logger.info("Démarrage de l'application")

        print("=== Mon projet Python ===")

        user_name = input("Entrez votre nom : ").strip()

        message = greet_user(user_name)

        print(message)

        logger.info("Programme exécuté avec succès")

    except KeyboardInterrupt:
        logger.warning("Programme interrompu par l'utilisateur (CTRL+C)")
        print("\nArrêt du programme.")

    except Exception as e:
        logger.error(f"Erreur inattendue : {e}", exc_info=True)
        print("Une erreur est survenue. Consulte les logs.")

    finally:
        logger.info("Fermeture de l'application")


# -------------------------
# ENTRY POINT
# -------------------------
if __name__ == "__main__":
    main()
    