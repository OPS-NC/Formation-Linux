# Corrigés · Jour 4

## 1. Conteneurs et machines virtuelles

**Un noyau ou deux ?** Le conteneur affiche le noyau du poste, `alp` affiche le sien. Deux noyaux en tout, même si la VM et l'image sont la même Alpine. Une image contient la partie « espace utilisateur » du schéma : bibliothèque C, outils, application. Pas de noyau, et en général pas d'init.

**Les processus.** `sleep` porte le numéro 1 dans le conteneur, et un numéro ordinaire sur le poste, où il est visible comme n'importe quel processus. L'inverse n'est pas vrai : le conteneur ne voit pas les processus du poste. Ceux d'`alp` sont invisibles aussi depuis le poste, parce qu'un autre noyau les gère.

**Discussion**

| Besoin | Choix | Raison |
| --- | --- | --- |
| Serveur de fichiers d'entreprise | VM | Service durable, disques, comptes |
| Site web modifié chaque semaine | Conteneur | On reconstruit l'image et on remplace |
| Logiciel de paie sous Windows | VM | Il faut un noyau Windows |
| Exercice sur `fdisk` et LVM | VM | Il faut de vrais disques et les droits sur le noyau |
| Dix versions de test | Conteneurs | Légers, isolés, jetables |

## 2. Images et conteneurs

**Exploration.** Alpine, un processus `master` en PID 1 et des `worker`. `docker exec -it web ss` : `executable file not found`. BusyBox fournit `netstat -tln`.

**Le conteneur jetable**

2. Oui. `restart` relance le même conteneur, sa couche modifiable est conservée.
3. Non, la page d'origine est revenue : c'est un nouveau conteneur, avec une couche vide.
4. Aucune. L'image est en lecture seule.

## 3. Construire une image

**Cache.** Seul `WORKDIR` est `CACHED`. `COPY . .` a changé, puisqu'`app.py` en fait partie, et tout ce qui suit est refait.

Version finale :

```dockerfile
FROM python:3.14-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
RUN useradd --create-home appli && mkdir /data && chown appli /data
USER appli
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]
```

Règle : du plus stable au plus changeant.

**Sans `chown`**, la page répond 500 et le journal se termine par `PermissionError: [Errno 13] Permission denied: '/data/visites'`. Le répertoire a été créé par root, les permissions du jour 1 s'appliquent aussi dans un conteneur.

`COPY . .` a disparu : le fichier `.dockerignore` reste utile, car il protège des oublis et allège le contexte.

## 4. Données et réseau

**Emplacement du volume.** `docker volume inspect` donne `/var/lib/docker/volumes/visites/_data`. Le répertoire est réservé à root : `sudo cat /var/lib/docker/volumes/visites/_data/visites`.

**Exercice**

1. Aucune réponse : hors du réseau `interne`, le nom `base` n'existe pas.
2. Le conteneur lui-même, pas le poste. D'où `Connection refused`.
3. Le port 80. `8080` n'existe que sur le poste, c'est `-p` qui le crée. Entre eux, les conteneurs utilisent le port réel du service :

   ```bash
   docker run --rm --network interne alpine:3.24 wget -qO- http://site
   ```

## 5. Docker Compose

1. Seul `appli` est recréé, `proxy` n'a pas changé. Le compteur continue, grâce au volume.
2. Le compteur continue aussi : `down` ne supprime pas les volumes nommés.
3. `504 Gateway Time-out` après trois secondes, et `upstream timed out` dans les journaux. Une erreur 502 ou 504 vient toujours du mandataire : c'est l'application placée derrière qu'il faut regarder.
4. `docker compose ps` montre `appli` démarrée depuis quelques secondes. En revanche, après un `docker compose stop`, elle resterait arrêtée : c'est le sens de `unless-stopped`.
