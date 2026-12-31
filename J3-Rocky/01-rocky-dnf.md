# J3 · 1. Rocky Linux et DNF

**Durée :** 1 h · **VM :** `roc`

**Objectif :** retrouver ses repères sur une distribution de la famille Red Hat et y gérer les paquets avec DNF.

## Avant de commencer

`roc` ne démarre pas avec un simple `vagrant up` : il faut la nommer. `deb` ne sert pas aujourd'hui, arrêtez-la pour libérer 2 Go de RAM.

```bash
vagrant halt deb
vagrant up alp roc
vagrant snapshot save roc j3-depart
vagrant ssh roc
```

Ce snapshot est le point de départ du TP du jour. Prenez-le avant toute manipulation.

## La famille Red Hat

```text
Fedora  -->  CentOS Stream  -->  RHEL  -->  Rocky Linux, AlmaLinux
(nouveautés)  (préparation)     (payant)    (gratuits, compatibles)
```

RHEL (Red Hat Enterprise Linux) est vendu avec un support, et beaucoup de logiciels professionnels ne sont certifiés que pour lui. Rocky Linux en est l'équivalent gratuit et vise la compatibilité complète. Ce que vous apprenez sur l'une vaut pour l'autre.

Chaque version majeure est suivie dix ans. Rocky 10 est sortie en 2025.

> Rocky 10 exige un processeur x86-64-v3, c'est-à-dire avec AVX2 : Intel Core de 2013 ou plus récent, AMD de 2015 ou plus récent. Sur une machine plus ancienne, il faut rester en Rocky 9.

## TP : troisième autopsie (15 min)

Reprenez les questions du jour 1. Les commandes sont celles de `deb`, sauf pour les paquets.

| Question | `deb` | `roc` |
| --- | --- | --- |
| Version, noyau | Debian 13, 6.12 | |
| Système de fichiers de `/` | ext4 | |
| Racine sur LVM ? | Oui | |
| Démarrage | BIOS, table MBR | |
| Noms des interfaces | `eth0`, `eth1` | |
| Outil qui gère le réseau | ifupdown | |
| Ce que désigne `/bin/sh` | `dash` | |
| Groupe d'administration | `sudo` | |
| Nombre de paquets | `dpkg -l \| grep -c ^ii` | `rpm -qa \| wc -l` |

Pour le démarrage, regardez si `/sys/firmware/efi` existe. Pour l'outil réseau : `nmcli device`.

`enp0s3` se lit « carte Ethernet, bus PCI 0, emplacement 3 ». Le nom dépend de l'endroit où la carte est branchée, pas de l'ordre de détection. C'est le comportement normal de systemd, sur Debian aussi : la box de `deb` l'a désactivé, comme le montre `net.ifnames=0` dans `/proc/cmdline`.

Réglez ensuite l'heure :

```bash
sudo timedatectl set-local-rtc 0
sudo timedatectl set-timezone Pacific/Noumea
timedatectl
```

La première ligne corrige un réglage de la box, qui lit l'horloge matérielle en heure locale au lieu d'UTC.

## DNF et RPM (25 min)

`rpm` connaît les paquets installés. `dnf` ajoute les dépôts et les dépendances. C'est le même partage qu'entre `dpkg` et `apt`.

| Geste | Debian | Rocky |
| --- | --- | --- |
| Rafraîchir les index | `apt update` | Automatique (`dnf makecache` pour forcer) |
| Installer, supprimer | `apt install`, `apt remove` | `dnf install`, `dnf remove` |
| Chercher un paquet | `apt search nginx` | `dnf search nginx` |
| Voir les mises à jour | `apt list --upgradable` | `dnf check-update` |
| Mettre à niveau | `apt full-upgrade` | `dnf upgrade` |
| Fichiers d'un paquet | `dpkg -L nginx` | `rpm -ql nginx` |
| À quel paquet appartient ce fichier ? | `dpkg -S /usr/bin/ls` | `rpm -qf /usr/bin/ls` |
| Quel paquet fournit cette commande ? | `apt-file search` | `dnf provides '*/semanage'` |

```bash
dnf repolist
dnf info nginx
sudo dnf install nginx
rpm -qf /usr/sbin/nginx
systemctl is-enabled nginx
systemctl is-active nginx
```

Première différence de comportement avec Debian : à l'installation, un service n'est ni démarré ni activé. L'administrateur décide.

```bash
sudo systemctl enable --now nginx
curl -I http://localhost
```

### Revenir en arrière

DNF garde un historique numéroté des transactions et sait en annuler une :

```bash
sudo dnf install traceroute
sudo dnf history
sudo dnf history info last
sudo dnf history undo last
```

`undo` désinstalle aussi les dépendances arrivées avec le paquet, et rien d'autre.

### EPEL

Les dépôts de Rocky sont volontairement réduits. EPEL (Extra Packages for Enterprise Linux), tenu par le projet Fedora, les complète :

```bash
dnf info htop                    # Error: No matching Packages to list
sudo dnf install epel-release
dnf repolist
sudo dnf install htop
```

À la première utilisation, DNF affiche l'empreinte de la clé du dépôt et demande de l'accepter.

> **Attention :** chaque dépôt ajouté est un tiers à qui vous donnez les droits de root. EPEL est un choix courant, un dépôt trouvé sur un forum ne l'est pas.

> Ne lancez pas `dnf upgrade` en salle : la box a un an de retard et plusieurs centaines de paquets seraient téléchargés. Sur un vrai serveur, c'est au contraire le premier geste.

---

Suite : [2. Processus et ressources](02-processus.md) · Corrigé : [jour 3](../corriges/jour-3.md#1-rocky-linux-et-dnf)
