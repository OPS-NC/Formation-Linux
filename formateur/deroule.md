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
| 7 | Arborescence 15 · types 10 · comptes 15 · permissions 20 · validation du TP 15 |

**Points d'attention**

- Séquence 4 : lancer l'installation de XFCE au début de l'exposé. Faire la séquence en démonstration si le débit manque.
- Séquence 6 : passer dans les rangs pendant l'identification des disques, avant le premier `fdisk`.
- Séquence 6 : les lettres `sdX` changent à chaque redémarrage de `deb`. Faire refaire `lsblk` après chaque `vagrant reload`.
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
| 15:15 – 16:30 | [TP final](../J2-Services-Reseau/TP-final.md) | 1 h 15 | `deb`, `alp` | Serveur web configuré, panne diagnostiquée |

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
- TP final : [pannes à injecter](pannes-tp-final.md).
