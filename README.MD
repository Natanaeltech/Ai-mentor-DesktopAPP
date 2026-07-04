
# AI Mentor Desktop

![Python](https://img.shields.io/badge/python-3.11-blue)
![PyQt6](https://img.shields.io/badge/PyQt-6-green)
![Ollama](https://img.shields.io/badge/Ollama-LLM-orange)
![License](https://img.shields.io/badge/licence-MIT-lightgrey)

Application desktop de mentorat IA local utilisant **PyQt6** et **Ollama** (Qwen3, DeepSeek Coder...).  
Accompagne les développeurs du niveau débutant à expert en Java, Spring, Docker, Kubernetes, Cybersécurité et bien plus, avec explications, exercices, quiz, laboratoires et suivi de progression.

---

## 🚀 Fonctionnalités

- 🔐 **Authentification** : inscription, connexion sécurisée (bcrypt), historique des connexions
- 💬 **Chat IA** : discussion avec un LLM local (Ollama), streaming des réponses, stop/régénération
- 📚 **Roadmap** : parcours d'apprentissage structuré (Java, Spring, DevOps, Cloud, Sécurité…)
- 🧪 **Quiz** : génération automatique de quiz par l'IA, correction et historique des scores
- 📄 **RAG** : import de documents (PDF, TXT, Markdown) et réponses enrichies par contexte
- 📊 **Statistiques** : progression, conversations, scores moyens
- ⚙️ **Paramètres** : choix du modèle, mode sombre/clair, prompt système
- 📁 **Historique** : conversations persistantes, favoris, recherche

---

## 🏗️ Architecture

Le projet suit les principes de la **Clean Architecture** :

Chaque couche ne dépend que de la couche intérieure. L'injection de dépendances est faite manuellement dans `MainWindow`.

    ai_mentor_desktop/
    ├── domain/ # Entités et interfaces métier
    ├── application/ # Services (cas d'usage)
    ├── infrastructure/ # Implémentations (DB, Ollama, RAG)
    ├── presentation/ # Interface utilisateur PyQt6
    └── main.py # Point d'entrée


---

## ⚙️ Prérequis

- Python 3.11+
- [Ollama](https://ollama.com/download) installé et lancé
- Modèles LLM téléchargés :
  ```bash
  ollama pull qwen3
  ollama pull nomic-embed-text   # pour le RAG

## Installations
Télécharger les modèles à l’intérieur du conteneur 🐋️ 
'''text

    docker exec -it ollama ollama pull qwen3
    docker exec -it ollama ollama pull qwen3-coder
    docker exec -it ollama ollama pull deepseek-coder
    docker exec -it ollama ollama pull nomic-embed-text

```bash
    git clone https://github.com/Natanaeltech/Ai-mentor-DesktopAPP.git
    cd ai-mentor-desktop
    python -m venv venv
    source venv/bin/activate   # ou venv\Scripts\activate       sous Windows
    pip install -r requirements.txt


