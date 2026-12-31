# Corrigé · TP du jour 1

[Énoncé](../J1-Systeme/TP-jour-1.md)

## 1 et 2. Disque et sauvegarde

Dans le `Vagrantfile` :

```ruby
:disks       => [1024, 1024, 2048]
```

```bash
vagrant reload deb
vagrant snapshot save deb avant-tp
vagrant ssh deb
lsblk
```

Dans la suite, le disque de 2 Go est `/dev/sdd`. **Vérifiez avec `lsblk` et adaptez** : la lettre peut être différente, et changer après chaque redémarrage.

## 3. Partition et système de fichiers

```bash
sudo fdisk /dev/sdd      # g, n, Entrée x3, p, w
sudo mkfs.ext4 -L data /dev/sdd1
lsblk -f /dev/sdd
```

## 4. Montage persistant

```bash
sudo mkdir -p /srv/data
UUID=$(sudo blkid -s UUID -o value /dev/sdd1)
echo "UUID=$UUID /srv/data ext4 defaults,nofail 0 2" | sudo tee -a /etc/fstab
sudo systemctl daemon-reload
sudo findmnt --verify
sudo mount -a
findmnt /srv/data
```

`tee -a` et non `sudo echo ... >> /etc/fstab` : la redirection serait faite par votre shell, sans les droits de root.

Depuis le poste : `vagrant reload deb`, puis de nouveau `findmnt /srv/data`. Si la source est passée de `/dev/sdd1` à `/dev/sdc1`, tout va bien : c'est exactement ce contre quoi l'UUID protège.

## 5. Comptes

```bash
sudo addgroup projet
sudo adduser alice
sudo adduser bob
sudo adduser carol
sudo usermod -aG projet alice
sudo usermod -aG projet bob
getent group projet
```

Si `projet`, `alice` ou `bob` existent depuis la séquence 7, `adduser` et `addgroup` le signalent : passez à la ligne suivante.

## 6. Droits

```bash
sudo chown root:projet /srv/data
sudo chmod 2770 /srv/data
stat -c '%A %U:%G' /srv/data
```

## Réponses

1. Supprimer, c'est modifier le **répertoire**. Le groupe `projet` a `w` et `x` sur `/srv/data`.
2. Les fichiers prendraient le groupe principal de leur créateur (`alice:alice`). `bob` pourrait encore les supprimer, mais n'y aurait accès qu'au titre des « autres ».

   Pour l'essayer, `sudo chmod 0770 /srv/data` ne suffit pas : sur un répertoire, `chmod` conserve le SGID tant qu'on ne le retire pas explicitement, avec `sudo chmod g-s /srv/data`.
3. `vagrant` n'est ni root ni membre de `projet`. Il a créé le répertoire **via `sudo`**, donc en tant que root.

**Variante fréquente :** `bob` lit le fichier d'`alice` mais ne peut pas le modifier. C'est l'`umask` d'`alice` qui joue : `0002` donne `rw-rw-r--`, `0022` donne `rw-r--r--`. Vérifiez avec `ls -l`.

## Pour aller plus loin

**Options de montage**

```text
UUID=... /srv/data ext4 defaults,nofail,noexec,nosuid,nodev 0 2
```

```bash
sudo systemctl daemon-reload
sudo mount -o remount /srv/data
sudo cp /bin/true /srv/data/essai
sudo /srv/data/essai          # Permission denied, même pour root
sudo rm /srv/data/essai
```

**Protéger les fichiers de chacun :** le sticky bit, comme sur `/tmp`.

```bash
sudo chmod 3770 /srv/data
stat -c '%A' /srv/data        # drwxrws--T
```

`bob` peut toujours lire les fichiers d'`alice` et créer les siens, mais plus les supprimer. Il ne peut plus non plus les modifier avec `>>` ou un éditeur, même en `rw-rw-r--` : dans un répertoire sticky ouvert en écriture au groupe, le noyau refuse d'ouvrir en création le fichier d'un autre (`fs.protected_regular`). Le partage devient donc surtout un partage en lecture.

**Avec LVM,** à la place de la partition montée directement :

```bash
sudo pvcreate /dev/sdd1
sudo vgcreate vgprojet /dev/sdd1
sudo lvcreate -n data -l 100%FREE vgprojet
sudo mkfs.ext4 -L data /dev/vgprojet/data
```

Partez d'un disque vierge : `vagrant snapshot restore deb avant-tp`.
