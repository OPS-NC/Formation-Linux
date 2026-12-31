# Formateur · Déroulé

Horaires indicatifs, de 8 h à 16 h 30, deux pauses et une heure de déjeuner.

## Jour 1 · Installer Linux, utiliser Bash et gérer le stockage

| Horaire | Séquence | Durée | VM | Production du stagiaire |
| --- | --- | --- | --- | --- |
| 08:00 – 08:30 | [1. Introduction](../J1-Systeme/01-introduction.md) | 30 min | aucune | Tableau Debian / Alpine complété |
| 08:30 – 09:45 | [2. Installation](../J1-Systeme/02-installation.md) | 1 h 15 | `deb`, `alp` | Fiche d'autopsie |
| 09:45 – 10:00 | Pause | | | |
| 10:00 – 11:15 | [3. Bash](../J1-Systeme/03-bash.md) | 1 h 15 | `deb` | Chasse au trésor en 8 commandes |
| 11:15 – 11:45 | [4. Interface graphique](../J1-Systeme/04-interface-graphique.md) | 30 min | `deb` | Session XFCE ouverte, type identifié |
| 11:45 – 12:45 | Déjeuner | | | |
| 12:45 – 13:45 | [5. Systèmes de fichiers](../J1-Systeme/05-systemes-de-fichiers.md) | 1 h | `deb` | Schéma disque → partition → FS → montage |
| 13:45 – 15:00 | [6. Stockage](../J1-Systeme/06-stockage.md) | 1 h 15 | `deb` | Disque du TP monté, volume LVM étendu |
| 15:00 – 15:15 | Pause | | | |
| 15:15 – 16:30 | [7. Utilisateurs](../J1-Systeme/07-utilisateurs-permissions.md) et [TP](../J1-Systeme/TP-jour-1.md) | 1 h 15 | `deb`, `alp` | TP du jour 1 validé |

### Minutage par séquence

| Séquence | Découpage |
| --- | --- |
| 1 | Tour de table et `vagrant up` 5 · noyau, shell, distribution 10 · Debian face à Alpine 10 · APT et APK 5 |
| 2 | Démonstration de l'installateur Debian 15 · `setup-alpine` 10 · Vagrant 15 · autopsie 25 · premiers réglages 10 |
| 3 | Cinq blocs de 15, chasse au trésor comprise |
| 4 | Briques 10 · pratique 15 · retour au texte et discussion 5 |
| 5 | Chaîne 10 · comparatif 15 · MBR et GPT 10 · LVM 15 · observation et démonstration des inodes 10 |
| 6 | Identifier 10 · partitionner 15 · monter 15 · LVM 20 · snapshot 10 · `dd` 5 |
| 7 | Arborescence 5 · types 5 · comptes 10 · permissions 10 · bits spéciaux 20 · exercice 10 · validation du TP 15 |

**Points d'attention**

- Séquence 4 : lancer l'installation de XFCE au début de l'exposé. Faire la séquence en démonstration si le débit manque.
- Séquence 6 : passer dans les rangs pendant l'identification des disques, avant le premier `fdisk`.
- Séquence 6 : les lettres `sdX` changent à chaque redémarrage de `deb`. Faire refaire `lsblk` après chaque `vagrant reload`.
- Séquence 7 : faire faire les trois démonstrations des bits spéciaux par chacun, dans l'ordre. Le problème d'abord, le bit ensuite. L'arborescence et les types se lisent en autonomie si le temps manque.
- Ne laisser partir personne sans le compte `formation` sur `alp`.

## Jour 2 · Services, réseau et administration distante

| Horaire | Séquence | Durée | VM | Production du stagiaire |
| --- | --- | --- | --- | --- |
| 08:00 – 08:45 | [1. Services et journaux](../J2-Services-Reseau/01-services-journaux.md) | 45 min | `deb`, `alp` | Table systemd / OpenRC, nginx actif sur `alp` |
| 08:45 – 10:15 | [2. Configuration réseau](../J2-Services-Reseau/02-reseau.md) | 1 h 30 | `deb`, `alp` | `eth1` persistante, `alp` joignable par son nom |
| 10:15 – 10:30 | Pause | | | |
| 10:30 – 12:00 | [3. Dépannage réseau](../J2-Services-Reseau/03-depannage-reseau.md) | 1 h 30 | `deb`, `alp` | Fiches de diagnostic de 5 pannes |
| 12:00 – 13:00 | Déjeuner | | | |
| 13:00 – 14:15 | [4. SSH](../J2-Services-Reseau/04-ssh.md) | 1 h 15 | `deb`, `alp` | Connexion par clé, `~/.ssh/config` |
| 14:15 – 15:00 | [5. Bonnes pratiques](../J2-Services-Reseau/05-bonnes-pratiques.md) | 45 min | `deb`, `alp` | Mot de passe SSH désactivé sur `alp` |
| 15:00 – 15:15 | Pause | | | |
| 15:15 – 16:30 | [TP du jour 2](../J2-Services-Reseau/TP-jour-2.md) | 1 h 15 | `deb`, `alp` | Serveur web configuré, panne diagnostiquée |

### Minutage par séquence

| Séquence | Découpage |
| --- | --- |
| 1 | PID 1 10 · systemd 15 · OpenRC 10 · pratique 10 |
| 2 | IPv4 20 · lire 15 · temporaire 15 · persistant 15 · passerelle 10 · noms 10 · DHCP et `alp` 5 |
| 3 | Méthode 15 · outils 25 · atelier 40 · mise en commun 10 |
| 4 | Principes 10 · clés 20 · configuration client 15 · transferts 15 · serveur 15 |
| 5 | Comptes et `sudo` 10 · permissions 10 · mises à jour 10 · mot de passe SSH 15 |
| TP | Consignes 5 · mise en service 45 · panne 20 · correction 5 |

**Points d'attention**

- Vérifier que chacun a pris `j2-depart` avant la séquence 1.
- Séquence 3 : rappeler aux binômes d'exécuter la remise en état complète après chaque panne, `pkill -CONT dhcpcd` compris.
- TP du jour 2 : [pannes à injecter](pannes-tp-jour-2.md).

## Jour 3 · Rocky Linux : sécuriser et automatiser

| Horaire | Séquence | Durée | VM | Production du stagiaire |
| --- | --- | --- | --- | --- |
| 08:00 – 09:00 | [1. Rocky Linux et DNF](../J3-Rocky/01-rocky-dnf.md) | 1 h | `roc` | Tableau `deb` / `roc` complété |
| 09:00 – 10:00 | [2. Processus et ressources](../J3-Rocky/02-processus.md) | 1 h | `roc` | Processus récalcitrant arrêté et expliqué |
| 10:00 – 10:15 | Pause | | | |
| 10:15 – 11:30 | [3. Réseau et pare-feu](../J3-Rocky/03-reseau-pare-feu.md) | 1 h 15 | `roc`, `alp` | HTTP ouvert, cockpit fermé |
| 11:30 – 12:30 | Déjeuner | | | |
| 12:30 – 13:45 | [4. SELinux](../J3-Rocky/04-selinux.md) | 1 h 15 | `roc` | Site servi en mode `Enforcing` |
| 13:45 – 15:00 | [5. Scripts et tâches planifiées](../J3-Rocky/05-scripts-planification.md) | 1 h 15 | `roc` | Sauvegarde planifiée |
| 15:00 – 15:15 | Pause | | | |
| 15:15 – 16:30 | [TP du jour 3](../J3-Rocky/TP-jour-3.md) | 1 h 15 | `roc`, `alp` | Intranet en service, panne diagnostiquée |

### Minutage par séquence

| Séquence | Découpage |
| --- | --- |
| 1 | Démarrage et famille Red Hat 15 · autopsie 15 · DNF 15 · historique et EPEL 15 |
| 2 | Processus et états 15 · arrière-plan et signaux 15 · exercice 10 · ressources 20 |
| 3 | NetworkManager 10 · créer la connexion 15 · pare-feu 35 · exercice 15 |
| 4 | Principe 10 · étiquettes 10 · TP 45 · booléens et méthode 10 |
| 5 | `if` 15 · boucles 10 · script 20 · planification 20 · exercice 10 |
| TP | Consignes 5 · mise en service 45 · panne 20 · correction 5 |

**Points d'attention**

- Lancer `vagrant up roc` dès l'accueil, et vérifier que chacun a pris `j3-depart` avant la séquence 1.
- Séquence 4 : ne pas dévoiler les pannes. Refuser `setenforce 0` comme solution.
- Séquence 5 : faire recopier le script par blocs, en testant après chacun, plutôt que d'un seul collage.
- TP : [pannes à injecter](pannes-tp-jour-3.md).

## Jour 4 · Docker

| Horaire | Séquence | Durée | Machine | Production du stagiaire |
| --- | --- | --- | --- | --- |
| 08:00 – 09:00 | [1. Conteneurs et VM](../J4-Docker/01-conteneurs-vm.md) | 1 h | poste, `alp` | Différence prouvée, choix argumentés |
| 09:00 – 10:15 | [2. Images et conteneurs](../J4-Docker/02-images-conteneurs.md) | 1 h 15 | poste | Cycle de vie maîtrisé |
| 10:15 – 10:30 | Pause | | | |
| 10:30 – 11:45 | [3. Construire une image](../J4-Docker/03-dockerfile.md) | 1 h 15 | poste | Image `bonjour:1.0` |
| 11:45 – 12:45 | Déjeuner | | | |
| 12:45 – 13:45 | [4. Données et réseau](../J4-Docker/04-donnees-reseau.md) | 1 h | poste | Compteur conservé, base joignable par son nom |
| 13:45 – 14:45 | [5. Docker Compose](../J4-Docker/05-compose.md) | 1 h | poste | Pile nginx et `bonjour` |
| 14:45 – 15:00 | Pause | | | |
| 15:00 – 16:30 | [TP final](../J4-Docker/TP-final.md) | 1 h 30 | poste | Carnet en service, panne diagnostiquée |

### Minutage par séquence

| Séquence | Découpage |
| --- | --- |
| 1 | Schéma 10 · TP 25 · mécanismes du noyau 10 · que choisir et discussion 15 |
| 2 | Vocabulaire 10 · premier service 25 · cycle de vie 15 · conteneur jetable 20 · ménage 5 |
| 3 | Première version 25 · cache 15 · root 15 · contexte 5 · partage 5 · reprise des erreurs 10 |
| 4 | Données 30 · réseau 15 · exercice 10 · nettoyage 5 |
| 5 | Première pile 30 · exercice 20 · secrets 10 |
| TP | Consignes et lecture du code 5 · mise en service 50 · panne 20 · correction et bilan 15 |

**Points d'attention**

- Séquence 1 : démarrer `alp` pendant l'accueil. Une fois la comparaison faite, éteindre toutes les VM.
- Séquence 3 : garder les fichiers de chacun, la séquence 5 repart du même répertoire.
- TP final : [pannes à injecter](pannes-tp-final.md).
