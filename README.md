# Formation Linux : 4 jours, pour débutants

En 4 jours (28 h), un débutant apprend à administrer et dépanner un serveur Linux, puis à mettre une application en conteneurs. Debian 13 sert de base, Alpine et Rocky Linux 10 montrent ce qui change d'une distribution à l'autre. Les trois premiers jours se déroulent sur un lab Vagrant propre à chaque stagiaire, le quatrième avec Docker, directement sur le poste.

| Élément | Contenu |
| --- | --- |
| Durée | 4 jours, 7 h de séquences par jour |
| Public | Techniciens, développeurs et administrateurs débutants sous Linux |
| Prérequis | Aisance sur un poste de travail ; notions de réseau utiles mais non exigées |
| Répartition | Environ 40 % d'apports et de démonstrations, 60 % de pratique |
| Évaluation | Un TP par jour, avec sa grille de validation. Le TP final clôt le jour 4 |

## Objectifs

À l'issue de la formation, vous saurez :

- décrire ce qui compose une distribution et gérer les paquets avec APT, APK et DNF ;
- travailler en ligne de commande Bash : fichiers, recherche, redirections, pipes, variables ;
- préparer un disque : partition, système de fichiers, montage persistant, LVM ;
- gérer utilisateurs, groupes et permissions ;
- piloter des services avec systemd et OpenRC et lire leurs journaux ;
- configurer une IP statique, une passerelle et un DNS, puis diagnostiquer une panne réseau ;
- administrer une machine à distance en SSH par clé et appliquer les bonnes pratiques de base ;
- surveiller les processus et les ressources d'un serveur ;
- configurer un pare-feu et corriger un blocage SELinux ;
- écrire un script de sauvegarde et le planifier ;
- expliquer ce qui sépare un conteneur d'une VM, construire une image et déployer une application avec Docker Compose.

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
| [**TP du jour 2**](J2-Services-Reseau/TP-jour-2.md) | 1 h 15 | Un serveur web, puis une panne |

### Jour 3 · Rocky Linux : sécuriser et automatiser

| Séquence | Durée | Pratique |
| --- | --- | --- |
| [1. Rocky Linux et DNF](J3-Rocky/01-rocky-dnf.md) | 1 h | Troisième autopsie, annuler une installation |
| [2. Processus et ressources](J3-Rocky/02-processus.md) | 1 h | Signaux, surcharge provoquée |
| [3. Réseau et pare-feu](J3-Rocky/03-reseau-pare-feu.md) | 1 h 15 | `nmcli`, firewalld |
| [4. SELinux](J3-Rocky/04-selinux.md) | 1 h 15 | Un site qui refuse de s'afficher |
| [5. Scripts et tâches planifiées](J3-Rocky/05-scripts-planification.md) | 1 h 15 | Sauvegarde automatique |
| [**TP du jour 3**](J3-Rocky/TP-jour-3.md) | 1 h 15 | Un intranet sauvegardé, puis une panne |

### Jour 4 · Docker

| Séquence | Durée | Pratique |
| --- | --- | --- |
| [1. Conteneurs et machines virtuelles](J4-Docker/01-conteneurs-vm.md) | 1 h | Prouver la différence |
| [2. Images et conteneurs](J4-Docker/02-images-conteneurs.md) | 1 h 15 | Le conteneur jetable |
| [3. Construire une image](J4-Docker/03-dockerfile.md) | 1 h 15 | Un Dockerfile et ses trois défauts |
| [4. Données et réseau](J4-Docker/04-donnees-reseau.md) | 1 h | Volumes, noms entre conteneurs |
| [5. Docker Compose](J4-Docker/05-compose.md) | 1 h | nginx devant une application |
| [**TP final**](J4-Docker/TP-final.md) | 1 h 30 | Un carnet de bord avec PostgreSQL, puis une panne |

## Le dépôt

| Dossier | Contenu |
| --- | --- |
| [`lab/`](lab/README.md) | Mise en place et commandes Vagrant |
| `J1-Systeme/`, `J2-Services-Reseau/`, `J3-Rocky/`, `J4-Docker/` | Séquences et TP |
| `fiches/` | À imprimer : [Debian / Alpine](fiches/debian-alpine.md), [autopsie](fiches/autopsie.md), [diagnostic](fiches/diagnostic-reseau.md) |
| `corriges/` | [Jour 1](corriges/jour-1.md), [TP du jour 1](corriges/tp-jour-1.md), [jour 2](corriges/jour-2.md), [TP du jour 2](corriges/tp-jour-2.md), [jour 3](corriges/jour-3.md), [TP du jour 3](corriges/tp-jour-3.md), [jour 4](corriges/jour-4.md), [TP final](corriges/tp-final.md) |
| `annexes/` | [Aide-mémoire](annexes/aide-memoire.md), [dépannage du lab](annexes/depannage-lab.md) |
| `formateur/` | [Préparation](formateur/preparation.md), [déroulé](formateur/deroule.md), pannes des TP du [jour 2](formateur/pannes-tp-jour-2.md), du [jour 3](formateur/pannes-tp-jour-3.md) et du [TP final](formateur/pannes-tp-final.md), [état de validation](formateur/a-valider.md) |

## État de validation

Les jours 1 et 2 ont été déroulés sous VirtualBox le 24 décembre 2026, les jours 3 et 4 le 31 décembre 2026, TP et pannes compris. Le détail, les particularités du lab et ce qui reste à vérifier sont dans [formateur/a-valider.md](formateur/a-valider.md).
