# Aide-mémoire

## Debian, Alpine, Rocky

| Geste | Debian 13 | Alpine | Rocky 10 |
| --- | --- | --- | --- |
| Mettre à jour les index | `apt update` | `apk update` | automatique, ou `dnf makecache` |
| Installer, supprimer | `apt install nginx`, `apt remove nginx` | `apk add nginx`, `apk del nginx` | `dnf install nginx`, `dnf remove nginx` |
| Chercher un paquet | `apt search nginx` | `apk search nginx` | `dnf search nginx` |
| Mettre à niveau | `apt full-upgrade` | `apk upgrade` | `dnf upgrade` |
| Fichiers d'un paquet | `dpkg -L nginx` | `apk info -L nginx` | `rpm -ql nginx` |
| Dépôts | `/etc/apt/sources.list`, `/etc/apt/sources.list.d/` | `/etc/apk/repositories` | `/etc/yum.repos.d/` |
| Démarrer un service | `systemctl start nginx` | `rc-service nginx start` | `systemctl start nginx` |
| Activer au démarrage | `systemctl enable nginx` | `rc-update add nginx default` | `systemctl enable nginx` |
| État des services | `systemctl --failed`, `systemctl list-units` | `rc-status` | `systemctl --failed` |
| Journaux | `journalctl -u nginx` | `/var/log/messages`, `/var/log/nginx/` | `journalctl -u nginx` |
| Adresses, routes | `ip -br addr`, `ip route` | `ip addr`, `ip route` | `ip -br addr`, `ip route` |
| Réseau persistant | `/etc/network/interfaces.d/`, `ifup` | `/etc/network/interfaces`, `rc-service networking restart` | `nmcli connection modify`, `up` |
| Service SSH | `ssh` | `sshd` | `sshd` |
| Ajouter à un groupe | `usermod -aG projet alice` | `addgroup alice projet` | `usermod -aG projet alice` |
| Groupe d'administration | `sudo` | `wheel` | `wheel` |
| Fuseau horaire | `timedatectl set-timezone` | `setup-timezone -i` | `timedatectl set-timezone` |
| Shell par défaut | `bash` | `ash` | `bash` |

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

## Permissions

| Mode | Affichage | Usage |
| --- | --- | --- |
| `640` | `rw-r-----` | Fichier lisible par le groupe |
| `755` | `rwxr-xr-x` | Programme, répertoire public |
| `2770` | `rwxrws---` | Répertoire d'équipe (SGID) |
| `1777` | `rwxrwxrwt` | Répertoire ouvert à tous (sticky) |
| `4755` | `rwsr-xr-x` | Programme lancé avec l'identité de son propriétaire (SUID) |

## Processus et planification

| Besoin | Commande |
| --- | --- |
| Chercher, arrêter | `pgrep -a nginx`, `kill <pid>`, puis `kill -9` en dernier recours |
| Charge, mémoire | `uptime` et `nproc`, `free -h` (colonne `available`) |
| Qui tient ce port, ces fichiers ? | `ss -tlnp`, `lsof +D <répertoire>` |
| Timers | `systemctl list-timers`, `systemd-analyze calendar '...'` |

## Pare-feu et SELinux, sur Rocky

| Besoin | Commande |
| --- | --- |
| Voir le pare-feu | `firewall-cmd --list-all` |
| Ouvrir pour de bon | `firewall-cmd --permanent --add-service=http`, puis `--reload` |
| Chercher un refus SELinux | `ausearch -m avc -ts recent` |
| Étiqueter un répertoire | `semanage fcontext -a -t httpd_sys_content_t '/srv/site(/.*)?'`, puis `restorecon -Rv /srv/site` |
| Autoriser un port | `semanage port -a -t http_port_t -p tcp 8085` |

## Docker

| Besoin | Commande |
| --- | --- |
| Lancer | `docker run -d --name web -p 127.0.0.1:8080:80 nginx:1.30-alpine` |
| Lister, lire, entrer | `docker ps -a`, `docker logs web`, `docker exec -it web sh` |
| Construire | `docker build -t bonjour:1.0 .` |
| Pile Compose | `docker compose up -d`, `ps`, `logs -f`, `down` |
| Tout supprimer, **données comprises** | `docker compose down -v` |
