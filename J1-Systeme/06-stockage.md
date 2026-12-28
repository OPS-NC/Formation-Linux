# J1 · 6. Stockage

**Durée :** 1 h 15 · **VM :** `deb`

**Objectif :** mettre un disque en service de bout en bout, puis agrandir un volume sans interruption.

Cette séquence est aussi le début du [TP du jour 1](TP-jour-1.md) : les blocs 1 à 3 correspondent à ses étapes 1 à 4. Lisez son énoncé maintenant.

> **Attention :** dans les commandes ci-dessous, `sdX`, `sdY` et `sdZ` sont à remplacer. Relisez la sortie de `lsblk` avant chaque `fdisk`, `mkfs`, `pvcreate` ou `dd`. `fdisk` n'écrit rien avant `w`. `mkfs.ext4` et `pvcreate` ne demandent confirmation que s'ils détectent des données existantes, `dd` jamais.

## Bloc 1 · Ajouter et identifier un disque (10 min)

Ajoutez le disque de 2 Go du TP. Dans le `Vagrantfile`, sur le poste :

```ruby
:disks       => [1024, 1024, 2048]
```

```bash
vagrant reload deb
vagrant snapshot save deb avant-tp
vagrant ssh deb
```

Ajoutez le disque d'abord, prenez le snapshot ensuite. Restaurer `avant-tp` rendra ainsi un disque vierge mais toujours branché.

Dans `deb` :

```bash
lsblk
sudo dmesg | grep -i 'sd[a-z]' | tail
ls -l /dev/disk/by-id
sudo blkid
```

Repérez les disques par leur taille, jamais par leur lettre supposée. Notez : TP (2 Go) = `sd__`, LVM (1 Go) = `sd__` et `sd__`.

> **Piège :** ces lettres ne valent que jusqu'au prochain démarrage. Après chaque `vagrant reload` ou `sudo reboot`, relancez `lsblk` et refaites l'identification : le disque système lui-même peut changer de lettre.

## Bloc 2 · Partitionner et formater (15 min)

```bash
sudo apt install fdisk dosfstools xfsprogs parted gdisk
sudo fdisk /dev/sdX
```

| Touche | Effet |
| --- | --- |
| `m` | Aide |
| `g` | Nouvelle table GPT |
| `n` | Nouvelle partition (`Entrée` trois fois : tout le disque) |
| `p` | Afficher le résultat avant d'écrire |
| `w` | Écrire et quitter |
| `q` | Quitter sans rien écrire |

```bash
lsblk /dev/sdX
sudo mkfs.ext4 -L data /dev/sdX1
lsblk -f /dev/sdX
```

## Bloc 3 · Monter, puis monter pour de bon (15 min)

Temporaire :

```bash
sudo mkdir -p /srv/data
sudo mount /dev/sdX1 /srv/data
findmnt /srv/data
sudo umount /srv/data
```

Persistant : récupérez l'UUID, puis ajoutez une ligne à `/etc/fstab`.

```bash
sudo blkid /dev/sdX1
sudo nano /etc/fstab
```

```text
# <source>    <montage>   <type> <options>        <dump> <pass>
UUID=xxxx     /srv/data   ext4   defaults,nofail  0      2
```

`nofail` laisse le système démarrer si le disque manque. Testez avant de redémarrer :

```bash
sudo systemctl daemon-reload
sudo findmnt --verify
sudo mount -a
findmnt /srv/data
```

`findmnt --verify` doit finir par `0 errors`. Les avertissements sur `/media/cdrom0` sont sans gravité : la VM n'a pas de lecteur.

Puis, depuis le poste, `vagrant reload deb`, et vérifiez à nouveau avec `findmnt /srv/data`. La source a peut-être changé de lettre : le montage a suivi, grâce à l'UUID.

> **Piège :** une ligne `fstab` fausse sans `nofail` bloque le démarrage en mode de secours, après 90 s d'attente. Et comme le compte root de `deb` est verrouillé, la console refuse l'accès (`the root account is locked`) : seul le snapshot permet de revenir.

## Bloc 4 · LVM (20 min)

`lvm2` est déjà installé : le système de `deb` s'en sert. Un groupe de volumes existe donc avant de commencer, repérez-le avec `sudo vgs` et n'y touchez pas.

On travaille sur les deux disques de 1 Go. Un seul est utilisé au départ :

```bash
sudo pvcreate /dev/sdY /dev/sdZ
sudo vgcreate vgdata /dev/sdY
sudo lvcreate -n lvapp -L 500M vgdata
sudo mkfs.ext4 /dev/vgdata/lvapp
sudo mkdir -p /srv/app
sudo mount /dev/vgdata/lvapp /srv/app
df -h /srv/app
```

L'application réclame 700 Mo de plus :

```bash
sudo lvextend -r -L +700M vgdata/lvapp
```

```text
Insufficient free space: 175 extents needed, but only 130 available
```

Lisez le message, vérifiez avec `sudo vgs`, puis ajoutez le second disque et recommencez, sans démonter :

```bash
sudo vgextend vgdata /dev/sdZ
sudo lvextend -r -L +700M vgdata/lvapp
df -h /srv/app
```

Que fait `-r` ? Refaites un `lvextend -L +100M` sans lui et comparez `sudo lvs` et `df -h`. Rattrapez avec `sudo resize2fs /dev/vgdata/lvapp`.

> XFS s'agrandit avec `xfs_growfs` et ne se réduit pas.

## Bloc 5 · Snapshot LVM (10 min)

```bash
echo "version 1" | sudo tee /srv/app/config
sudo lvcreate -s -n snap -L 200M vgdata/lvapp
echo "version 2" | sudo tee /srv/app/config

sudo mkdir -p /mnt/snap
sudo mount -o ro /dev/vgdata/snap /mnt/snap
cat /srv/app/config /mnt/snap/config
sudo lvs
```

Le snapshot ne stocke que les différences. S'il se remplit, il devient inutilisable. Il vit sur les mêmes disques que l'original et ne remplace donc pas une sauvegarde.

```bash
sudo umount /mnt/snap
sudo lvremove vgdata/snap
```

## Bloc 6 · `dd` (5 min)

`dd` copie des octets bruts, sans rien savoir de leur contenu. Sauvegardez le premier Mo du disque du TP, où se trouve la table de partitions :

```bash
sudo dd if=/dev/sdX of=/root/sdX-debut.bin bs=1M count=1 status=progress
sudo file /root/sdX-debut.bin
```

`if` = source, `of` = destination. Les inverser détruit le disque. Relisez-les deux fois avant de valider.

---

Suite : [7. Utilisateurs et permissions](07-utilisateurs-permissions.md) · Corrigé : [jour 1](../corriges/jour-1.md#6-stockage)
