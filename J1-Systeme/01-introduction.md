# J1 · 1. Introduction à Linux

**Durée :** 30 min · **VM :** aucune, `vagrant up` tourne en fond

**Objectif :** situer noyau, shell et distribution, et savoir ce qui distingue Debian d'Alpine.

## Avant de commencer

Lancez la construction du lab, elle se fera pendant l'exposé :

```bash
vagrant up
```

## Noyau, espace utilisateur, shell

« Linux » désigne au sens strict le noyau, le programme qui parle au matériel et partage le processeur, la mémoire et les disques entre les programmes. Tout le reste tourne au-dessus, dans l'espace utilisateur.

```text
+--------------------------------------------------+
|  Applications : nginx, ssh, éditeur, navigateur  |
|  Shell : bash, ash                               |  espace
|  Outils : ls, cp, grep                           |  utilisateur
|  Init : systemd, OpenRC                          |
|  Bibliothèque C : glibc, musl                    |
+--------------- appels système -------------------+
|  Noyau Linux : processus, mémoire, fichiers,     |  espace
|  réseau, pilotes                                 |  noyau
+--------------------------------------------------+
|  Matériel                                        |
+--------------------------------------------------+
```

Le shell est un programme ordinaire. Il lit une ligne, lance la commande, affiche le résultat. On peut en changer sans toucher au reste.

## Une distribution

Une distribution = noyau + bibliothèque C + init + gestionnaire de paquets + choix par défaut.

Deux distributions partagent donc le même noyau mais peuvent différer sur tout le reste, comme `deb` et `alp` dans le lab.

Debian vise la stabilité et la couverture, avec des dizaines de milliers de paquets et un système complet. Alpine vise la légèreté, avec une bibliothèque C réduite et un seul binaire (BusyBox) pour la plupart des commandes de base. Un même nom de commande peut donc cacher deux programmes : `ls` n'est pas le même sur `deb` et sur `alp`.

Une troisième distribution, Rocky Linux, arrivera le jour 3.

## Les paquets

Un paquet contient des fichiers, une version et des dépendances. Le gestionnaire de paquets télécharge depuis des dépôts signés, installe les dépendances et sait tout retirer.

| Geste | Debian (APT) | Alpine (APK) |
| --- | --- | --- |
| Mettre à jour les index | `apt update` | `apk update` |
| Installer | `apt install nginx` | `apk add nginx` |
| Supprimer | `apt remove nginx` | `apk del nginx` |
| Chercher | `apt search nginx` | `apk search nginx` |

## Exercice

Complétez la fiche [Debian face à Alpine](../fiches/debian-alpine.md) pendant l'exposé. Vous vérifierez vos réponses sur les VM à la séquence suivante.

---

Suite : [2. Installation des deux VM](02-installation.md) · Corrigé : [jour 1](../corriges/jour-1.md#1-introduction)
