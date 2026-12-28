# J1 · 5. Systèmes de fichiers

**Durée :** 1 h · **VM :** `deb`

**Objectif :** relier disque, partition, système de fichiers et point de montage, et choisir un système de fichiers en connaissance de cause.

## La chaîne

```text
disque       table de         partition     système de      point de
/dev/sdb --> partitions  -->  /dev/sdb1 --> fichiers   -->  montage
             (GPT, MBR)                     (ext4, XFS)     /srv/data
```

Chaque maillon a son outil : `fdisk` pour la table et les partitions, `mkfs` pour le système de fichiers, `mount` pour le montage.

Il n'y a pas de lettre de lecteur sous Linux : tout s'accroche à une arborescence unique, qui part de `/`.

## Blocs, inodes, superbloc

Le bloc est l'unité de stockage des données, souvent 4 Kio. L'inode est la fiche d'un fichier : propriétaire, droits, dates, emplacement des blocs. Le nom du fichier n'y figure pas, il est dans le répertoire. Le superbloc est la carte d'identité du système de fichiers.

```bash
mkdir -p ~/liens && cd ~/liens
echo contenu > original
ln original physique             # deuxième nom pour le même inode
ln -s original symbolique        # petit fichier qui contient un chemin
ls -li
stat original
rm original
cat physique                     # fonctionne encore
cat symbolique                   # lien cassé
```

Pourquoi l'un survit-il et pas l'autre ?

## Quel système de fichiers ?

| Système | Journalisé | Droits POSIX | Agrandir | Réduire | Usage typique |
| --- | --- | --- | --- | --- | --- |
| ext4 | Oui | Oui | À chaud | Démonté seulement | Choix par défaut sous Debian |
| XFS | Oui | Oui | À chaud | Non | Gros volumes, gros fichiers |
| FAT (vfat, exFAT) | Non | Non | Non | Non | Clés USB, partition EFI |
| NTFS | Oui | Non nativement | Avec `ntfsresize` | Avec `ntfsresize` | Échange avec Windows |

La journalisation note les changements avant de les appliquer. Après une coupure, le système rejoue le journal au lieu de tout vérifier.

## MBR ou GPT

| | MBR (`dos`) | GPT |
| --- | --- | --- |
| Partitions | 4 primaires, ou 3 et une étendue contenant des logiques | 128 |
| Taille maximale | 2 To | Bien au-delà des disques actuels |
| Copie de secours | Non | Oui, en fin de disque |
| Démarrage | BIOS | UEFI, et BIOS avec une petite partition dédiée |

Pour un nouveau disque : GPT. Outils : `fdisk`, `gdisk`, `parted`.

**Identifiants stables.** `/dev/sdb` dépend de l'ordre de détection et change d'un démarrage à l'autre sur `deb` : le disque système peut s'appeler `sda` un jour et `sdc` le lendemain. L'UUID et le label sont écrits dans le système de fichiers : ils suivent le disque.

```bash
sudo blkid
```

## LVM en trois mots

```text
/dev/sdb --> volume physique --\
                                >-- groupe de volumes --> volume logique --> ext4
/dev/sdc --> volume physique --/        vgdata               lvapp
```

LVM ajoute une couche entre les disques et les systèmes de fichiers. Avec elle, on redimensionne un volume, on agrège plusieurs disques et on prend des snapshots. C'est aussi une couche de plus à comprendre et à dépanner.

## TP : observer le disque de `deb` (10 min)

Repérez d'abord le disque système : c'est celui de 64 Go, `sda` ou une autre lettre. Remplacez `sdX` en conséquence.

```bash
lsblk -f
sudo fdisk -l /dev/sdX
sudo pvs; sudo vgs; sudo lvs
sudo tune2fs -l "$(findmnt -no SOURCE /)" | head -n 20
df -h /
df -i /
```

1. Dessinez la chaîne complète, du disque système jusqu'à `/`. Combien de maillons ?
2. Le disque système est-il en MBR ou en GPT ?
3. Pourquoi existe-t-il une partition 5 alors qu'il n'y a ni 3 ni 4 ?
4. `/boot` est-il sur LVM ?

## TP : plein, mais pas plein (5 min)

On crée un petit système de fichiers dans un simple fichier, avec volontairement très peu d'inodes :

```bash
truncate -s 20M ~/petit.img
sudo mkfs.ext4 -q -N 256 ~/petit.img
sudo mkdir -p /mnt/petit
sudo mount -o loop ~/petit.img /mnt/petit
sudo sh -c 'for i in $(seq 1 400); do touch /mnt/petit/f$i || break; done'
```

```text
touch: cannot touch '/mnt/petit/f253': No space left on device
```

Trouvez l'explication :

```bash
df -h /mnt/petit
df -i /mnt/petit
```

Nettoyez :

```bash
sudo umount /mnt/petit
rm ~/petit.img
```

> Le fichier vous appartient, mais `mkfs.ext4` demande quand même `sudo` : le programme est dans `/usr/sbin`, absent du `PATH` d'un utilisateur ordinaire sous Debian. Sans `sudo`, la réponse est `command not found`. Même chose pour `swapon`, `fdisk` ou `sysctl`.

---

Suite : [6. Stockage](06-stockage.md) · Corrigé : [jour 1](../corriges/jour-1.md#5-systèmes-de-fichiers)
