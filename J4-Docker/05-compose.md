# J4 · 5. Docker Compose

**Durée :** 1 h · **Machine :** votre poste

**Objectif :** décrire plusieurs conteneurs dans un fichier, et gérer l'ensemble d'une seule commande.

## Le principe

`compose.yaml` décrit l'état voulu : services, réseaux, volumes. `docker compose up` compare avec ce qui tourne et fait le nécessaire. C'est l'idée du `Vagrantfile`, appliquée aux conteneurs.

## Une première pile (30 min)

On place nginx devant `bonjour`. Le visiteur ne parle qu'à nginx, qui transmet la demande : on dit que c'est un mandataire inverse (*reverse proxy*). Montage courant, où nginx s'occupe du chiffrement et des fichiers statiques.

```text
navigateur --> 127.0.0.1:8080 --> [ proxy : nginx ] --> [ appli : bonjour ] --> volume visites
                                   \________ réseau créé par Compose ________/
```

Dans `J4-Docker/bonjour/`, créez `proxy.conf` :

```text
server {
    listen 80;
    location / {
        proxy_pass http://appli:8000;
        proxy_connect_timeout 3s;
    }
}
```

Puis `compose.yaml` :

```yaml
services:
  appli:
    build: .
    environment:
      MESSAGE: "Bonjour depuis Compose"
    volumes:
      - visites:/data
    restart: unless-stopped

  proxy:
    image: nginx:1.30-alpine
    ports:
      - "127.0.0.1:8080:80"
    volumes:
      - ./proxy.conf:/etc/nginx/conf.d/default.conf:ro
    depends_on:
      - appli
    restart: unless-stopped

volumes:
  visites:
```

> **Piège :** en YAML, l'indentation a un sens. Des espaces, jamais de tabulations, et le même décalage pour les éléments d'un même niveau.

```bash
docker compose config            # vérifie et affiche le fichier interprété
docker compose up -d --build
docker compose ps
curl http://localhost:8080
```

`proxy_connect_timeout` : au-delà de trois secondes sans réponse d'`appli`, nginx renonce. Par défaut, il attend une minute.

Retrouvez dans le fichier chaque option des commandes `docker run` de ce matin. Où est passé `--network` ? Compose crée un réseau pour le projet, et chaque service y est joignable par son nom : c'est ainsi que `proxy.conf` trouve `appli`.

| Besoin | Commande |
| --- | --- |
| Démarrer, ou appliquer un changement | `docker compose up -d` |
| Reconstruire l'image avant | `docker compose up -d --build` |
| État, journaux | `docker compose ps`, `docker compose logs -f appli` |
| Un shell dans un service | `docker compose exec proxy sh` |
| Tout arrêter et supprimer, sauf les volumes | `docker compose down` |
| Supprimer aussi les **données** | `docker compose down -v` |

## Exercice (20 min)

1. Changez `MESSAGE`, puis relancez `docker compose up -d`. Quels conteneurs sont recréés ? Le compteur est-il conservé ?
2. Faites `docker compose down`, puis `up -d`. Et cette fois ?
3. Arrêtez seulement `appli`. Quel code d'erreur renvoie nginx ? Que disent les journaux du service `proxy` ?
4. `restart: unless-stopped` : vérifiez qu'un programme qui s'arrête repart, avec `docker compose exec appli sh -c 'kill 1'`, puis `docker compose ps`.

## Les secrets (10 min)

Un mot de passe n'a pas sa place dans `compose.yaml`, qui sera partagé. Compose lit les variables d'un fichier `.env` posé à côté :

```text
DB_PASSWORD=choisissez-le
```

```yaml
    environment:
      DB_PASSWORD: ${DB_PASSWORD}
```

Le `.env` reste sur la machine, en mode `600`, et figure dans `.gitignore`. On fournit à sa place un `.env.exemple` sans vraie valeur.

Arrêtez la pile avant le TP : `docker compose down`.

---

Suite : [TP final](TP-final.md) · Corrigé : [jour 4](../corriges/jour-4.md#5-docker-compose)
