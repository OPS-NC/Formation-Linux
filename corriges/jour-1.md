# Corrigés · Jour 1

Les sorties sont indicatives : versions, tailles et numéros varient d'un poste à l'autre.

## 1. Introduction

| Critère | Debian 13 | Alpine |
| --- | --- | --- |
| Bibliothèque C | glibc | musl |
| Outils de base | GNU coreutils | BusyBox |
| Init | systemd | OpenRC |
| Paquets | APT, fichiers `.deb` | APK, fichiers `.apk` |
| Shell par défaut | bash | ash (BusyBox) |
| Rythme | Une version stable environ tous les 2 ans, 5 ans de suivi avec le LTS | Une version tous les 6 mois, 2 ans de suivi |
| Terrain habituel | Serveur généraliste, poste de travail | Conteneurs, embarqué, appliances |

## 2. Installation

**Lecture du Vagrantfile**

1. `:ram => 2048`, transmis à VirtualBox par `modifyvm --memory`.
2. `:auto_config => false`.
3. Deux de 1 Go pour `deb`, aucun pour `alp` (pas de clé `:disks`).

La troisième machine, `roc`, servira le jour 3. `:autostart => false` explique que `vagrant up` ne l'ait pas créée.

**Autopsie**

| Question | `deb` | `alp` |
| --- | --- | --- |
| Version | Debian 13 (trixie), noyau 6.12 | Alpine 3.24, noyau 6.18 |
| Partitions du disque système | Partition 1 (`/boot`), 2 étendue, 5 (LVM) | `sda1` (`/boot`), `sda2` (`/`) |
| Système de fichiers de `/` | ext4 | ext4 |
| Racine sur LVM | Oui, groupe `debian-13-vg` | Non |
| Swap | Oui, 3 Go, volume logique `swap_1` | Non |
| `vagrant` | UID 1000, groupe `sudo` entre autres | UID 1000, groupe `wheel` entre autres |
| `sudo -l` | Tout, sans mot de passe | Tout, sans mot de passe |
| `eth0` | 10.0.2.15/24 en DHCP | 10.0.2.15/24 en DHCP |
| `eth1` | Aucune adresse IPv4 | 192.168.56.120/24 |
| Passerelle | 10.0.2.2 | 10.0.2.2 |

**Synthèse**

1. Non : `/` est sur un volume logique. L'installateur a été lancé avec « assisté, utiliser tout un disque avec LVM ».
2. `alp`. Sur une petite machine ou un conteneur, on préfère souvent l'absence de swap à une machine qui rame.
3. Debian en a près du double (environ 340 contre 190 sur ces deux boxes) : outils découpés en nombreux paquets, documentation, outils système complets. Alpine regroupe l'essentiel dans BusyBox.

## 3. Bash

**1.** `type cd ls` : `cd` est une commande interne du shell. `ls` est un programme, `/usr/bin/ls`, éventuellement annoncé comme un alias (`ls --color=auto`).

**2.** `-t`. Le plus utile au quotidien : `ls -lt`, ou `ls -ltr` pour finir par le plus récent.

**3.** `ls /etc/*.conf`

**4.** Avec `sudo`, car une partie de `/var` est interdite aux utilisateurs :

```bash
sudo find /var -type f -size +1M -mtime -7
```

**5.** `find / -perm -4000 -type f 2>/dev/null`

On y trouve `passwd`, `su`, `sudo`, `mount`, `chsh`… : des programmes qui doivent agir en root pour un utilisateur ordinaire.

**6.** `cut -d: -f7 /etc/passwd | sort | uniq -c`. Le `sort` est indispensable : `uniq` ne regroupe que des lignes voisines.

**7.** Les erreurs à écarter sont celles de `journalctl` :

```bash
sudo journalctl -b 2>/dev/null | grep -i error > ~/erreurs.txt
```

**8.**

```bash
echo "Libre   : $(df -h / | tail -n 1 | tr -s ' ' | cut -d' ' -f4)"
```

**Point Alpine.** `bash` affiche `deux` sur les deux machines. `sh` répond par une erreur de syntaxe sur les deux : ni `dash` ni `ash` ne connaissent les tableaux.

## 4. Interface graphique

- LightDM lance XFCE sur Xorg : `echo $XDG_SESSION_TYPE` renvoie `x11`.
- `loginctl` montre la session graphique (sur `seat0`, l'écran) et, si elle est ouverte, la session `vagrant ssh` (sans `seat`). Ce sont deux sessions du même utilisateur. La ligne de classe `manager` n'est pas une connexion : c'est le systemd personnel de `vagrant`.
- Sur un serveur, la réponse par défaut est non. Exceptions : un logiciel qui n'a pas d'autre interface, un poste d'administration, un serveur de bureaux distants.

## 5. Systèmes de fichiers

**Liens.** `physique` est un second nom du même inode : les données vivent tant qu'il reste un nom. `symbolique` contient le texte `original`, qui ne mène plus à rien.

**Observation de `deb`**

Avec un disque système nommé `sda` (la lettre peut différer) :

1. `sda` → table MBR → `sda5` → volume physique → groupe `debian-13-vg` → volume `root` → ext4 → `/`.
2. MBR : `fdisk -l` affiche `Disklabel type: dos`.
3. `sda2` est une partition étendue, un conteneur. Les partitions logiques qu'elle contient sont numérotées à partir de 5, même si 3 et 4 sont libres.
4. Non : `/boot` est directement sur `sda1`, ce qui simplifie le travail du chargeur de démarrage.

**Plein, mais pas plein**

```text
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       19M   50K   18M   1% /mnt/petit

Filesystem     Inodes IUsed IFree IUse% Mounted on
/dev/loop0        264   264     0  100% /mnt/petit
```

Un inode par fichier, même vide. Cas réels : files de courrier, caches et sessions PHP, qui produisent des millions de petits fichiers.

## 6. Stockage

**Bloc 1.** Le disque du TP est celui de 2 Go. Souvent `sdd`, mais pas toujours, et la lettre peut changer à chaque démarrage : seule la taille fait foi.

**Bloc 3.** Le contrôle qui compte est celui d'après redémarrage.

**Bloc 4.** 130 blocs de 4 Mo libres sur `sdY`, soit 520 Mo, pour 700 demandés. Après `vgextend`, le groupe offre l'espace des deux disques.

`-r` (`--resizefs`) agrandit aussi le système de fichiers. Sans lui, `lvs` montre le volume agrandi, mais `df -h` garde l'ancienne taille jusqu'à `resize2fs`.

**Bloc 5.** `/srv/app/config` contient `version 2`, `/mnt/snap/config` contient `version 1`.

Si le montage du snapshot d'un volume **XFS** échoue pour UUID en double, ajoutez `-o ro,nouuid`.

## 7. Utilisateurs et permissions

1. `755`, `600`, `2770`.
2. `rw-r--r--`, `rwxr-x---`, `rwxrwxrwt`.
3. Non : `Permission denied`. Il faut le droit `x` sur **chaque** répertoire du chemin. C'est le cas par défaut sous Debian 13, où `adduser` crée les répertoires personnels en `700`.

   ```bash
   sudo -u alice touch /home/alice/note.txt
   ls -ld /home/alice
   sudo -u bob cat /home/alice/note.txt
   ```

4. `r`. Avec `x` seul, on traverse sans pouvoir lister.
5. SGID sur le répertoire `compta`. Sticky bit sur le dossier de dépôt. SUID sur le programme, avec root pour propriétaire. Sous Debian 13, `ping` n'en a plus besoin : le noyau autorise directement cet usage.
