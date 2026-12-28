# Formation Linux : 2 jours, Debian 13 et Alpine

En 2 jours (14 h), un débutant apprend à installer, administrer et dépanner un serveur Debian 13, avec Alpine comme point de comparaison permanent. Chaque stagiaire travaille sur son propre lab Vagrant : une VM Debian 13 (`deb`) et une VM Alpine (`alp`).

| Élément | Contenu |
| --- | --- |
| Durée | 2 jours, 7 h de séquences par jour |
| Public | Techniciens, développeurs et administrateurs débutants sous Linux |
| Prérequis | Aisance sur un poste de travail ; notions de réseau utiles mais non exigées |
| Répartition | Environ 40 % d'apports et de démonstrations, 60 % de pratique |
| Évaluation | TP du jour 1 et TP final, chacun avec une grille de validation |

## Objectifs

À l'issue de la formation, vous saurez :

- décrire ce qui compose une distribution et gérer les paquets avec APT et APK ;
- travailler en ligne de commande Bash : fichiers, recherche, redirections, pipes, variables ;
- préparer un disque : partition, système de fichiers, montage persistant, LVM ;
- gérer utilisateurs, groupes et permissions ;
- piloter des services avec systemd et OpenRC et lire leurs journaux ;
- configurer une IP statique, une passerelle et un DNS, puis diagnostiquer une panne réseau ;
- administrer une machine à distance en SSH par clé et appliquer les bonnes pratiques de base.

## Démarrer

1. Préparer le poste et le lab : [lab/README.md](lab/README.md).
2. Suivre les séquences dans l'ordre, un fichier par séquence.
3. Chercher d'abord, consulter le corrigé ensuite.

## Programme

### Jour 1 · Installer Linux, utiliser Bash et gérer le stockage

| Séquence | Durée | Pratique |
| --- | --- | --- |
| [1. Introduction à Linux](J1-Systeme/01-introduction.md) | 30 min | Tableau Debian / Alpine |
| [2. Installation des deux VM](J1-Systeme/02-installation.md) | 1 h 15 | Autopsie de deux systèmes |
| [3. Bash](J1-Systeme/03-bash.md) | 1 h 15 | Chasse au trésor en 8 commandes |
| [4. Interface graphique légère](J1-Systeme/04-interface-graphique.md) | 30 min | Installer puis désactiver XFCE |
| [5. Systèmes de fichiers](J1-Systeme/05-systemes-de-fichiers.md) | 1 h | Liens, inodes, observation du disque |
| [6. Stockage](J1-Systeme/06-stockage.md) | 1 h 15 | Partition, `fstab`, LVM à chaud |
| [7. Utilisateurs et permissions](J1-Systeme/07-utilisateurs-permissions.md) | 1 h 15 | Comptes, droits, SGID |
| [**TP du jour 1**](J1-Systeme/TP-jour-1.md) | dans 6 et 7 | Un espace partagé persistant |

### Jour 2 · Services, réseau et administration distante

| Séquence | Durée | Pratique |
| --- | --- | --- |
| [1. Services et journaux](J2-Services-Reseau/01-services-journaux.md) | 45 min | systemd face à OpenRC |
| [2. Configuration réseau](J2-Services-Reseau/02-reseau.md) | 1 h 30 | IP statique, passerelle, noms |
| [3. Dépannage réseau](J2-Services-Reseau/03-depannage-reseau.md) | 1 h 30 | Cinq pannes en binômes |
| [4. SSH](J2-Services-Reseau/04-ssh.md) | 1 h 15 | Clés, configuration, transferts |
| [5. Bonnes pratiques](J2-Services-Reseau/05-bonnes-pratiques.md) | 45 min | Désactiver le mot de passe SSH |
| [**TP final**](J2-Services-Reseau/TP-final.md) | 1 h 15 | Un serveur web, puis une panne |

## Le dépôt

| Dossier | Contenu |
| --- | --- |
| [`lab/`](lab/README.md) | Mise en place et commandes Vagrant |
| `J1-Systeme/`, `J2-Services-Reseau/` | Séquences et TP |
| `fiches/` | À imprimer : [Debian / Alpine](fiches/debian-alpine.md), [autopsie](fiches/autopsie.md), [diagnostic](fiches/diagnostic-reseau.md) |
| `corriges/` | [Jour 1](corriges/jour-1.md), [TP du jour 1](corriges/tp-jour-1.md), [jour 2](corriges/jour-2.md), [TP final](corriges/tp-final.md) |
| `annexes/` | [Aide-mémoire](annexes/aide-memoire.md), [dépannage du lab](annexes/depannage-lab.md) |
| `formateur/` | [Préparation](formateur/preparation.md), [déroulé](formateur/deroule.md), [pannes du TP final](formateur/pannes-tp-final.md), [état de validation](formateur/a-valider.md) |

## État de validation

Les deux jours ont été déroulés sous VirtualBox le 24 décembre 2026, TP et pannes compris. Le détail, les particularités du lab et ce qui reste à vérifier sont dans [formateur/a-valider.md](formateur/a-valider.md).
