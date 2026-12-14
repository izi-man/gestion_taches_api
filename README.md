# API REST — Gestion de tâches

CRUD pédagogique réalisé avec Django REST Framework et SQLite.

## Installation
Python 3.10+ conseillé.

```bash
python -m venv venv
```
Active l'environnement :
- Windows : `venv\\Scripts\\activate`
- macOS/Linux : `source venv/bin/activate`

Installe les dépendances :
```bash
pip install -r requirements.txt
```

## Base de données et lancement
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```
Ouvre ensuite http://127.0.0.1:8000/api/tasks/ . L'interface DRF permet de tester l'API depuis le navigateur.

## Routes CRUD
| Méthode | URL | Action | Code habituel |
|---|---|---|---|
| GET | `/api/tasks/` | Lire toutes les tâches | 200 |
| POST | `/api/tasks/` | Créer une tâche | 201 + Location |
| GET | `/api/tasks/1/` | Lire une tâche | 200 |
| PUT | `/api/tasks/1/` | Remplacer les champs modifiables | 200 |
| PATCH | `/api/tasks/1/` | Modifier certains champs | 200 |
| DELETE | `/api/tasks/1/` | Supprimer une tâche | 204, sans corps |

Une ressource inexistante renvoie 404 ; des données invalides renvoient 400.

## Exemple JSON
POST `/api/tasks/` :
```json
{"title":"Réviser le cours REST","description":"Comprendre les méthodes HTTP","completed":false}
```
PATCH `/api/tasks/1/` :
```json
{"completed":true}
```

## Organisation des fichiers
- `config/urls.py` : branche `/api/` vers l'application.
- `tasks/urls.py` : définit les routes avec le routeur DRF.
- `tasks/views.py` : contrôleur HTTP ; reçoit la requête et construit la réponse.
- `tasks/serializers.py` : valide les données et convertit les objets en JSON.
- `tasks/services.py` : regroupe les opérations métier CRUD.
- `tasks/models.py` : décrit la table Task.
- `db.sqlite3` : base créée après les migrations.

## À expliquer à l'oral
CRUD = Create, Read, Update, Delete : POST, GET, PUT/PATCH, DELETE.
L'API expose une ressource (`tasks`) via des URL et des méthodes HTTP. Les échanges utilisent JSON.
Les données sont persistées dans SQLite. L'API est stateless : chaque requête contient les éléments
nécessaires à son traitement ; les données métier sont conservées dans la base.

L'authentification est désactivée pour simplifier cet exercice local ; ne pas utiliser ce réglage tel quel
pour une API publique en production.
