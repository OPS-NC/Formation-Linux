# Corrigé · TP final

[Énoncé](../J4-Docker/TP-final.md)

Lecture du code : les variables sont `DB_HOST`, `DB_NAME`, `DB_USER` et `DB_PASSWORD`. Au démarrage, `app.py` crée sa table ; si la base ne répond pas, il s'arrête sur une erreur. D'où l'intérêt du contrôle de santé.

## 1. L'image

`J4-Docker/carnet/Dockerfile` :

```dockerfile
FROM python:3.14-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
COPY templates templates
RUN useradd --create-home appli
USER appli
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]
```

`COPY templates .` copierait le **contenu** du répertoire dans `/app` : Flask ne trouverait plus `templates/index.html`, et la page répondrait 500.

`.dockerignore` :

```text
.git
.env
__pycache__
Dockerfile
compose.yaml
*.sql
```

## 2 et 3. La pile

`J4-Docker/carnet/compose.yaml` :

```yaml
services:
  web:
    build: .
    ports:
      - "127.0.0.1:8080:8000"
    environment:
      DB_HOST: db
      DB_NAME: carnet
      DB_USER: carnet
      DB_PASSWORD: ${DB_PASSWORD}
    depends_on:
      db:
        condition: service_healthy
    restart: unless-stopped

  db:
    image: postgres:18-alpine
    environment:
      POSTGRES_DB: carnet
      POSTGRES_USER: carnet
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - donnees:/var/lib/postgresql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U carnet"]
      interval: 5s
      retries: 10
    restart: unless-stopped

volumes:
  donnees:
```

`DB_HOST: db` : le nom du service. `localhost` désignerait le conteneur `web` lui-même.

```bash
echo "DB_PASSWORD=un-mot-de-passe" > .env
chmod 600 .env
docker compose up -d --build
docker compose ps
curl http://localhost:8080/sante
```

> Beaucoup d'exemples trouvés en ligne montent le volume sur `/var/lib/postgresql/data`. C'était juste jusqu'à PostgreSQL 17. Depuis la version 18, l'image attend `/var/lib/postgresql`.

## Pannes possibles

| Symptôme | Révélée par | Cause | Correctif |
| --- | --- | --- | --- |
| Erreur 500 au bout de quelques secondes | `docker compose ps -a`, `docker compose logs web` | `db` arrêtée | `docker compose up -d` |
| Connexion interrompue (`Connection reset by peer`) | `docker compose ps` : `8080->8001` | Mauvais port de conteneur | Remettre `8000` dans `compose.yaml`, puis `up -d` |
| `web` redémarre en boucle | `docker compose logs web` : `password authentication failed` | `.env` modifié après la création de la base | Remettre l'ancien mot de passe, puis `up -d` |
| Les notes ont disparu | `docker compose config`, `docker compose exec db df -h /var/lib/postgresql` | Volume monté au mauvais endroit | Remettre `/var/lib/postgresql`, puis `down` et `up -d` : les notes reviennent |
| `web` redémarre en boucle | `docker compose logs web` : `connection to server at "127.0.0.1"` | `DB_HOST: localhost` | Remettre `db`, puis `up -d` |

**Mot de passe.** `POSTGRES_PASSWORD` ne sert qu'à la première initialisation, quand le volume est vide. Le changer ensuite ne modifie pas la base, seulement ce que `web` envoie.

**Notes disparues.** Le volume `donnees` est intact, mais plus rien ne le lit. Un `docker compose down -v` lancé dans la panique les supprimerait pour de bon : observer avant de modifier.

## Bilan

| | Debian, jour 2 | Rocky, jour 3 | Conteneurs, jour 4 |
| --- | --- | --- | --- |
| Fichiers du site | `/var/www/html` | `/srv/intranet` | Dans l'image |
| Données | Sur le disque | Sur le disque, archivées chaque nuit | Dans un volume |
| Relance le service | systemd | systemd | Docker, `restart:` |
| Journaux | `journalctl`, `/var/log/nginx` | idem | `docker compose logs` |
| Ouvrir un port | Aucun pare-feu par défaut | `firewall-cmd`, `semanage port` | `ports:` |
| Refaire ailleurs | Rejouer toutes les commandes | idem | Copier le répertoire, `docker compose up -d` |
