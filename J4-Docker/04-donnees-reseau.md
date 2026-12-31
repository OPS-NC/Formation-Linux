# J4 · 4. Données et réseau

**Durée :** 1 h · **Machine :** votre poste

**Objectif :** conserver les données au-delà du conteneur, et faire dialoguer deux conteneurs.

## Conserver les données (30 min)

Reprenez `bonjour:1.0` :

```bash
docker run -d --name b1 -p 127.0.0.1:8000:8000 bonjour:1.0
curl http://localhost:8000
curl http://localhost:8000
docker rm -f b1
```

Relancez-le : le compteur repart de 1. On sort donc les données du conteneur, comme on montait un disque sur `/srv/data`.

### Le volume

```bash
docker volume create visites
docker run -d --name b1 -p 127.0.0.1:8000:8000 -v visites:/data bonjour:1.0
curl http://localhost:8000
docker rm -f b1
docker run -d --name b1 -p 127.0.0.1:8000:8000 -v visites:/data bonjour:1.0
curl http://localhost:8000       # le compteur continue
docker volume ls
docker volume inspect visites
```

Où sont les données sur le poste ? Lisez-les avec `sudo cat`.

### Le montage d'un répertoire

On peut aussi monter un répertoire du poste, pratique pour un site en cours d'écriture ou un fichier de configuration :

```bash
mkdir -p ~/site
echo "<h1>Version 1</h1>" > ~/site/index.html
docker run -d --name site -p 127.0.0.1:8080:80 \
       -v ~/site:/usr/share/nginx/html:ro nginx:1.30-alpine
curl http://localhost:8080
echo "<h1>Version 2</h1>" > ~/site/index.html
curl http://localhost:8080
```

`:ro` interdit au conteneur d'écrire chez vous.

| | Volume | Répertoire monté |
| --- | --- | --- |
| Écriture | `-v visites:/data` | `-v ~/site:/data`, un chemin |
| Géré par | Docker | Vous |
| Usage | Données d'une application, base de données | Configuration, développement |

> **Piège :** si le nom n'est pas un chemin (`site` au lieu de `./site` ou `~/site`), Docker crée un volume de ce nom, vide, sans prévenir. Et si le chemin n'existe pas sur le poste, il crée un répertoire vide qui appartient à root.

> Sur Rocky, on utilise plutôt Podman, qui accepte les mêmes commandes. SELinux y bloquerait ce montage : un conteneur ne lit pas les fichiers d'un répertoire personnel. On ajoute `:z` (`-v ~/site:/data:ro,z`), qui pose la bonne étiquette, comme `restorecon` hier.

## Faire dialoguer deux conteneurs (25 min)

Chaque conteneur a sa propre interface et sa propre adresse, sur un réseau privé du poste :

```bash
docker network ls
docker inspect -f '{{.NetworkSettings.Networks.bridge.IPAddress}}' site
ip -br addr show docker0
```

Cette adresse change à chaque recréation. On passe donc par des noms. Sur un réseau que vous créez, Docker fournit un DNS, et chaque conteneur est joignable par le sien :

```bash
docker network create interne
docker run -d --name base --network interne \
       -e POSTGRES_PASSWORD=secret postgres:18-alpine
docker run --rm --network interne alpine:3.24 getent hosts base
docker run --rm -it --network interne postgres:18-alpine \
       psql -h base -U postgres -c 'SELECT version();'
```

Mot de passe : `secret`.

Aucun `-p` : la base est joignable depuis le réseau `interne`, pas depuis le poste ni l'extérieur. C'est ce que l'on veut pour une base de données.

### Exercice (10 min)

1. Lancez la même commande `getent` sans `--network interne`. Que se passe-t-il ?
2. Depuis un conteneur, que désigne `localhost` ? Testez : `docker run --rm alpine:3.24 wget -qO- http://localhost:8080`, alors que le site répond sur le poste.
3. Reliez `site` au réseau avec `docker network connect interne site`, puis affichez sa page depuis un conteneur Alpine. Quel port utilisez-vous, 80 ou 8080 ?

## Nettoyer

```bash
docker rm -f -v b1 site base
docker network rm interne
docker volume rm visites
```

L'image de PostgreSQL crée elle-même un volume, sans nom, pour ses données. `-v` le supprime avec le conteneur ; sinon il reste sur le disque.

Quatre objets, dix options, l'ordre à respecter : à la main, c'est déjà trop. La séquence suivante met tout cela dans un fichier.

---

Suite : [5. Docker Compose](05-compose.md) · Corrigé : [jour 4](../corriges/jour-4.md#4-données-et-réseau)
