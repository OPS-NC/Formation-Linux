# J4 · 3. Construire une image

**Durée :** 1 h 15 · **Machine :** votre poste

**Objectif :** écrire un Dockerfile, comprendre ses couches et corriger ses défauts courants.

## L'application

[`bonjour/`](bonjour/) contient un petit site en Python : `app.py`, et `requirements.txt` qui liste ses deux dépendances. Lisez `app.py`. Il affiche un message, le nom de la machine, le noyau, et compte les visites dans `/data/visites`.

Pour l'installer sur un serveur, il faudrait Python, les dépendances, un compte, un service systemd. Le Dockerfile décrit tout cela une fois pour toutes.

## Première version (25 min)

Dans `J4-Docker/bonjour/`, créez un fichier nommé `Dockerfile` :

```dockerfile
FROM python:3.14-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
RUN mkdir /data
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]
```

| Instruction | Rôle | Quand |
| --- | --- | --- |
| `FROM` | Image de départ | Construction |
| `WORKDIR` | Répertoire courant, créé si besoin | Construction et exécution |
| `COPY` | Copie du poste vers l'image | Construction |
| `RUN` | Exécute une commande et garde le résultat | Construction |
| `CMD` | Programme à lancer | Exécution |

```bash
cd J4-Docker/bonjour
docker build -t bonjour:0.1 .
docker run -d --name b1 -p 127.0.0.1:8000:8000 bonjour:0.1
curl http://localhost:8000
curl http://localhost:8000
```

Le `.` final est le contexte : le répertoire envoyé à Docker, le seul où `COPY` peut puiser.

`0.0.0.0` signifie « toutes les interfaces ». Avec `127.0.0.1`, l'application n'écouterait qu'à l'intérieur du conteneur, et `-p` ne mènerait nulle part. C'est la même question que l'adresse d'écoute vue avec `ss -tln`.

Changez le message sans toucher à l'image :

```bash
docker rm -f b1
docker run -d --name b1 -p 127.0.0.1:8000:8000 -e MESSAGE="Bienvenue" bonjour:0.1
curl http://localhost:8000
```

La même image sert en test et en production, seules les variables changent.

## Défaut n° 1 : le cache (15 min)

```bash
docker history bonjour:0.1
```

Chaque instruction produit une couche, conservée en cache. À la construction suivante, Docker réutilise les couches tant que rien n'a changé. À la première différence, il refait celle-là **et toutes les suivantes**.

Modifiez le texte par défaut `"Bonjour"` dans `app.py`, puis reconstruisez :

```bash
docker build -t bonjour:0.2 .
```

Quelles étapes sont marquées `CACHED` ? Les dépendances n'ont pas changé, et pourtant `pip install` repart de zéro.

**À vous :** réorganisez le Dockerfile pour qu'une modification d'`app.py` ne relance plus `pip install`. Indice : il faut deux `COPY`.

## Défaut n° 2 : root (15 min)

```bash
docker exec b1 id
```

L'application tourne en root. Le conteneur limite les dégâts, mais il partage le noyau du poste : autant ne pas donner cet avantage à un attaquant. C'est la règle du jour 1, le minimum de droits.

Remplacez `RUN mkdir /data` par ces deux lignes, juste avant `CMD` :

```dockerfile
RUN useradd --create-home appli && mkdir /data && chown appli /data
USER appli
```

`USER` s'applique à tout ce qui suit, y compris `CMD`. Pourquoi faut-il le `chown` ? Essayez sans, et lisez `docker logs b1`.

Construisez `bonjour:1.0`, remplacez le conteneur (`docker rm -f b1`, puis `docker run`) et vérifiez avec `docker exec b1 id`.

## Défaut n° 3 : ce qu'on ne voulait pas embarquer (5 min)

`COPY . .` copie tout le contexte, y compris un `.git` ou un fichier de mots de passe. Nommez ce que vous copiez, et créez un fichier `.dockerignore` :

```text
.git
.env
__pycache__
Dockerfile
```

> **Attention :** un secret copié dans une couche y reste, même si une instruction suivante l'efface. Les mots de passe se donnent à l'exécution, jamais à la construction.

## Partager une image

`docker push` envoie une image vers un registre, `docker pull` la récupère. Dans une entreprise, le registre est interne et l'image est construite par une chaîne automatique, pas sur un poste. Sans registre, on peut passer par un fichier :

```bash
docker save bonjour:1.0 | gzip > /tmp/bonjour.tar.gz
docker load < /tmp/bonjour.tar.gz
```

Nettoyez : `docker rm -f b1`.

---

Suite : [4. Données et réseau](04-donnees-reseau.md) · Corrigé : [jour 4](../corriges/jour-4.md#3-construire-une-image)
