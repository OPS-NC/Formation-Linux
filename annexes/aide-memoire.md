# Aide-mémoire Debian / Alpine

| Geste | Debian 13 | Alpine |
| --- | --- | --- |
| Mettre à jour les index | `apt update` | `apk update` |
| Installer, supprimer | `apt install nginx`, `apt remove nginx` | `apk add nginx`, `apk del nginx` |
| Chercher un paquet | `apt search nginx` | `apk search nginx` |
| Mettre à niveau | `apt full-upgrade` | `apk upgrade` |
| Fichiers d'un paquet | `dpkg -L nginx` | `apk info -L nginx` |
| Dépôts | `/etc/apt/sources.list`, `/etc/apt/sources.list.d/` | `/etc/apk/repositories` |
| Démarrer un service | `systemctl start nginx` | `rc-service nginx start` |
| Activer au démarrage | `systemctl enable nginx` | `rc-update add nginx default` |
| État des services | `systemctl --failed`, `systemctl list-units` | `rc-status` |
| Journaux | `journalctl -u nginx` | `/var/log/messages`, `/var/log/nginx/` |
| Adresses, routes | `ip -br addr`, `ip route` | `ip addr`, `ip route` |
| Réseau persistant | `/etc/network/interfaces.d/`, `ifup` | `/etc/network/interfaces`, `rc-service networking restart` |
| Service SSH | `ssh` | `sshd` |
| Ajouter à un groupe | `usermod -aG projet alice` | `addgroup alice projet` |
| Groupe d'administration | `sudo` | `wheel` |
| Fuseau horaire | `timedatectl set-timezone` | `setup-timezone -i` |
| Shell par défaut | `bash` | `ash` |

Les commandes qui modifient le système demandent `sudo`.

## Stockage

| Besoin | Commande |
| --- | --- |
| Voir disques, systèmes de fichiers, montages | `lsblk -f`, `findmnt` |
| Partitionner | `fdisk /dev/sdX` |
| Formater | `mkfs.ext4 -L nom /dev/sdX1` |
| Lire l'UUID | `blkid` |
| Tester `/etc/fstab` | `findmnt --verify`, `mount -a` |
| Espace, inodes | `df -h`, `df -i` |
| État LVM | `pvs`, `vgs`, `lvs` |
| Agrandir à chaud | `lvextend -r -L +1G vg/lv` |

## Diagnostic réseau, dans l'ordre

```bash
ip -br link                      # lien
ip -br addr                      # adresse et masque
ping -c 3 <voisin>               # voisin
ip route get <destination>       # route
getent hosts <nom>               # nom
sudo ss -tlnp                    # service à l'écoute
nc -zv <hôte> <port>             # port joignable
```
