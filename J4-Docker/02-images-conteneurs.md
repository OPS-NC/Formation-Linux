# J4 · 2. Images et conteneurs

**Durée :** 1 h 15 · **Machine :** votre poste

**Objectif :** lancer, observer, modifier et supprimer des conteneurs sans se perdre.

## Vocabulaire

| Terme | Définition | Comparaison Vagrant |
| --- | --- | --- |
| Image | Modèle en lecture seule : fichiers et commande de départ | La box |
| Conteneur | Une exécution de cette image | La VM |
| Registre | Serveur d'images. Par défaut, Docker Hub | Le catalogue de boxes |
| Étiquette (*tag*) | Version d'une image : `nginx:1.30-alpine` | La version de la box |

Sans étiquette, Docker prend `latest`. Ce n'est qu'un nom, qui ne garantit ni la nouveauté ni la stabilité : demain, il désignera autre chose. Précisez toujours une version.

Sur Docker Hub, les images dites officielles (`nginx`, `postgres`, `debian`) sont tenues par Docker et les projets concernés. Pour les autres, posez-vous la même question que pour un dépôt EPEL : à qui fait-on confiance ?

## Un premier service (25 min)

```bash
docker pull nginx:1.30-alpine
docker image ls
docker run -d --name web -p 127.0.0.1:8080:80 nginx:1.30-alpine
docker ps
curl -I http://localhost:8080
```

| Option | Effet |
| --- | --- |
| `-d` | En arrière-plan |
| `--name web` | Un nom, au lieu d'un nom tiré au hasard |
| `-p 127.0.0.1:8080:80` | Le port 8080 du poste mène au port 80 du conteneur |
| `--rm` | Supprimer le conteneur dès qu'il s'arrête |
| `-it` | Garder un terminal interactif |
| `-e NOM=valeur` | Une variable d'environnement |

> **Piège :** `-p 8080:80`, sans adresse, ouvre le port à tout le réseau. Docker écrit ses propres règles de pare-feu, et `ufw` ne les bloque pas. Gardez `127.0.0.1` tant que le service ne concerne que vous.

Les gestes d'administration de la semaine, version Docker :

| Vous cherchez | Sur un serveur | Avec Docker |
| --- | --- | --- |
| Ce qui tourne | `systemctl list-units` | `docker ps` |
| Les journaux | `journalctl -fu nginx` | `docker logs -f web` |
| Les ressources | `top` | `docker stats` |
| Un shell | `ssh` | `docker exec -it web sh` |
| Arrêter, démarrer | `systemctl stop`, `start` | `docker stop web`, `docker start web` |
| La configuration | Fichiers dans `/etc` | `docker inspect web` |

Essayez-les tous. Dans le conteneur, retrouvez la distribution, la liste des processus et le PID de nginx. Quel programme connu manque pour vérifier les ports ? Une image contient le strict nécessaire.

## Le cycle de vie (15 min)

```bash
docker run alpine:3.24 ls /inexistant
docker ps
docker ps -a
```

Le conteneur n'est pas dans `docker ps` : un conteneur vit aussi longtemps que son programme principal. `ls` a fini, le conteneur s'est arrêté. Il existe encore, avec ses journaux et son code retour :

```bash
docker logs <nom>
docker rm <nom>
```

Quand un conteneur « ne démarre pas », il a en général démarré, puis son programme s'est arrêté. Le réflexe : `docker ps -a`, puis `docker logs`.

## TP : le conteneur jetable (20 min)

1. Remplacez la page d'accueil, directement dans le conteneur :

   ```bash
   docker exec web sh -c 'echo "<h1>Ma page</h1>" > /usr/share/nginx/html/index.html'
   curl http://localhost:8080
   docker diff web
   ```

2. Redémarrez-le avec `docker restart web`. La page est-elle toujours là ?
3. Supprimez-le, puis relancez la même commande `docker run` qu'au début. Et maintenant ?
4. Combien de fois l'image a-t-elle été modifiée ?

```text
conteneur "web"     [ couche modifiable : index.html changé ]   supprimée par docker rm
                    ----------------------------------------
image nginx         [ configuration, page d'accueil         ]
(lecture seule)     [ nginx                                 ]   partagées par tous les
                    [ Alpine                                ]   conteneurs de cette image
```

Chaque conteneur écrit dans sa propre couche, qui disparaît avec lui. On ne répare donc pas un conteneur à la main : on corrige l'image ou la commande de lancement, puis on le remplace. Restent deux questions : comment fabriquer sa propre image (séquence 3), et où ranger les données (séquence 4) ?

## Faire le ménage (5 min)

```bash
docker rm -f web                 # arrête et supprime
docker container prune           # supprime les conteneurs arrêtés
docker system df                 # place occupée
```

> **Attention :** `docker system prune -a --volumes` supprime beaucoup plus que ce que l'on croit, données comprises. Lisez la liste affichée avant de confirmer.

---

Suite : [3. Construire une image](03-dockerfile.md) · Corrigé : [jour 4](../corriges/jour-4.md#2-images-et-conteneurs)
