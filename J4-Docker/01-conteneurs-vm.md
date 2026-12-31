# J4 · 1. Conteneurs et machines virtuelles

**Durée :** 1 h · **Machine :** votre poste Ubuntu, et `alp` pour comparer

**Objectif :** savoir ce qu'est un conteneur, le prouver par l'observation, et choisir entre conteneur et VM.

## Avant de commencer

Aujourd'hui, on travaille directement sur le poste. Vagrant ne sert plus, sauf `alp`, le temps d'une comparaison :

```bash
vagrant halt deb roc
vagrant up alp
docker version
docker run --rm hello-world
```

`docker version` doit afficher une partie `Client` et une partie `Server`. Si la seconde manque, voir le [dépannage](../annexes/depannage-lab.md#docker).

## Deux façons d'isoler

```text
      Machine virtuelle                        Conteneur

+----------+  +----------+            +----------+  +----------+
| Appli    |  | Appli    |            | Appli    |  | Appli    |
| Outils   |  | Outils   |            | Outils   |  | Outils   |
| Noyau    |  | Noyau    |            +----------+--+----------+
+----------+--+----------+            |  Docker                |
|  Hyperviseur (VBox)    |            +------------------------+
+------------------------+            |  Noyau du poste        |
|  Noyau du poste        |            +------------------------+
+------------------------+            |  Matériel              |
|  Matériel              |            +------------------------+
+------------------------+
```

Une VM simule une machine complète : disque, carte réseau, démarrage, noyau. Un conteneur est un groupe de processus ordinaires, lancés par le noyau du poste, à qui ce noyau cache le reste du système.

## TP : le prouver (25 min)

Une seule commande à connaître pour l'instant, les options viendront à la séquence suivante :

```text
docker run --rm alpine:3.24 uname -r
           |    |           +-- la commande à lancer dedans
           |    +-------------- l'image : le système de fichiers à utiliser
           +------------------- supprimer le conteneur quand la commande est finie
```

Ouvrez deux terminaux, l'un sur le poste, l'autre dans `alp`. La VM et l'image Docker sont la même distribution, Alpine 3.24.

### 1. Un noyau ou deux ?

```bash
uname -r                                     # sur le poste
vagrant ssh alp -c 'uname -r'                # dans la VM
docker run --rm alpine:3.24 uname -r         # dans un conteneur
docker run --rm debian:13 cat /etc/os-release
```

Trois systèmes, mais combien de noyaux ? Reprenez le schéma du jour 1 (matériel, noyau, espace utilisateur) : quelle partie une image contient-elle ?

### 2. Où sont les processus ?

```bash
docker run -d --name dodo alpine:3.24 sleep 1000
docker exec dodo ps
ps -o pid,ppid,user,cmd -C sleep
```

`docker exec` lance une commande dans un conteneur qui tourne. Le même `sleep` a deux numéros : lesquels ? Depuis le conteneur, voyez-vous les processus du poste ? Cherchez maintenant un processus d'`alp` dans le `ps` du poste, par exemple `crond` : vous ne trouverez qu'un programme, `VBoxHeadless`.

### 3. Combien de temps, combien de place ?

```bash
time docker run --rm alpine:3.24 true
docker image ls alpine
```

Relevé sur le poste du formateur :

| | VM `alp` | Conteneur `alpine` |
| --- | --- | --- |
| Démarrage | 26 s | moins d'1 s |
| Espace disque | 177 Mo utilisés | 13 Mo |
| Processus au repos | environ 80, noyau compris | 1 |
| Mémoire | jusqu'à 512 Mo, réservés à la VM | celle du programme |

### 4. Arrêter

```bash
time docker stop dodo
docker rm dodo
```

Dix secondes pour arrêter un `sleep`. Docker envoie `TERM`, attend, puis envoie `KILL`. Or `sleep` est ici le PID 1 du conteneur, et le noyau ignore les signaux que le PID 1 n'a pas prévu de traiter. Un programme bien écrit s'arrête tout de suite, vous le verrez avec nginx.

## Comment fait le noyau ?

| Mécanisme | Rôle | Vu dans le TP |
| --- | --- | --- |
| Espaces de noms (*namespaces*) | Ce que le processus voit : ses PID, son réseau, ses montages, son nom d'hôte | `ps` n'affiche que `sleep` |
| Groupes de contrôle (*cgroups*) | Ce qu'il consomme : mémoire, processeur | Ci-dessous |
| Image en couches | Son système de fichiers | `/etc/os-release` différent |

systemd utilise les mêmes groupes de contrôle pour les services : c'est ce qu'affiche la ligne `CGroup` de `systemctl status`.

```bash
docker run --name gourmand --memory 64m python:3.14-slim \
       python -c 'x = "a" * 500_000_000'
echo "code $?"
docker inspect -f '{{.State.OOMKilled}}' gourmand
docker rm gourmand
```

Le programme demande 500 Mo, le conteneur en a 64. Le noyau l'a tué : 137 = 128 + 9, le numéro du signal `KILL`.

## Que choisir ?

| Critère | VM | Conteneur |
| --- | --- | --- |
| Isolation | Forte : un noyau chacun | Plus faible : une faille du noyau touche tout le monde |
| Système | N'importe lequel, Windows compris | Linux, avec le noyau de l'hôte |
| Durée de vie | Mois ou années, on la met à jour | On le jette et on le remplace |
| Contenu | Un système complet, plusieurs services | Une application |
| Configuration | À la main, ou avec un outil | Décrite dans un fichier, reproductible |

Les deux se combinent. Chez un hébergeur, vos conteneurs tournent presque toujours dans une VM. Sous Windows et macOS, Docker Desktop lance discrètement une VM Linux, puisqu'il lui faut un noyau Linux.

**Discussion.** VM ou conteneur ? Un serveur de fichiers d'entreprise, un site web qui change chaque semaine, un logiciel de paie sous Windows, un exercice sur `fdisk` et LVM, dix versions de test d'une même application.

> **Attention :** appartenir au groupe `docker` revient à être root sur le poste. `docker run --rm -v /etc:/hote alpine:3.24 cat /hote/shadow` lit le fichier des mots de passe sans `sudo`. N'ajoutez à ce groupe que des administrateurs.

Terminez avec `vagrant halt alp` : les VM ont fini leur travail.

---

Suite : [2. Images et conteneurs](02-images-conteneurs.md) · Corrigé : [jour 4](../corriges/jour-4.md#1-conteneurs-et-machines-virtuelles)
