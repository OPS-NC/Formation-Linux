# Dépannage du lab

| Situation | Que faire |
| --- | --- |
| `vagrant ssh deb` ne répond plus (`eth0` cassée) | `ssh vagrant@192.168.56.110` depuis le poste, ou la console VirtualBox (compte `vagrant`), sinon restaurer le snapshot |
| `eth1` n'a pas d'adresse sur `deb`, le jour 1 ou au début du jour 2 | Normal : elle se configure à la main, [jour 2, séquence 2](../J2-Services-Reseau/02-reseau.md#configuration-persistante) |
| `eth1` n'a toujours pas d'adresse après `ifup`, qui répond `already configured` | `sudo ifdown --force eth1`, `sudo ip addr flush dev eth1`, puis `sudo ifup eth1` |
| `eth1` perd son adresse au redémarrage | La ligne `auto eth1` manque dans `/etc/network/interfaces.d/eth1` |
| `alp` ou `roc` répond de façon irrégulière | Une autre VM du poste utilise peut-être la même adresse : `VBoxManage list runningvms` |
| `deb` démarre en mode de secours (`fstab` erroné) | Restaurer `avant-tp`. La console ne permet pas de réparer : le compte root est verrouillé, le mode secours refuse l'accès |
| `deb` reste figée sur un écran noir pendant un `sudo reboot`, surtout après une restauration de snapshot | Attendre une minute, puis `vagrant reload deb` depuis le poste : Vagrant force l'arrêt |
| `sda` n'est plus le disque système | Normal : les lettres changent d'un démarrage à l'autre. Se repérer à la taille avec `lsblk` |
| `command not found` pour `mkfs.ext4`, `swapon`, `fdisk`… sur `deb` | Ajouter `sudo` : ces programmes sont dans `/usr/sbin`, hors du `PATH` ordinaire |
| Accès SSH perdu sur `alp` | `vagrant ssh alp` fonctionne toujours : Vagrant utilise sa propre clé |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` depuis le poste | Normal après un `vagrant destroy` : `ssh-keygen -R 192.168.56.110` |
| Un disque supplémentaire manque dans `lsblk` | Voir [la gestion des disques](../lab/README.md#comment-les-disques-sont-gérés) |
| `vagrant up` échoue sur un disque déjà existant | Un ancien fichier subsiste dans `.vagrant/disks/`. Après un `vagrant destroy`, le supprimer |
| Mauvais disque formaté | Restaurer le snapshot, et relire `lsblk` avant `fdisk`, `mkfs` ou `dd` |
| Clavier américain dans la console | `vagrant` se tape `vqgrqnt` sur un clavier français |
| `roc` ne démarre pas, `Fatal glibc error: CPU does not support x86-64-v3` | Processeur trop ancien pour Rocky 10. Changer `:box` pour `bento/rockylinux-9` ; les séquences n'y ont pas été testées |

## Docker

| Situation | Que faire |
| --- | --- |
| `permission denied while trying to connect to the Docker daemon socket` | Le compte n'est pas dans le groupe `docker`, ou la session date d'avant : `sudo usermod -aG docker $USER`, puis se reconnecter |
| `Cannot connect to the Docker daemon` | `sudo systemctl enable --now docker` |
| `toomanyrequests` | Limite de Docker Hub atteinte : `docker login`, ou `docker load` depuis le poste formateur |
| `address already in use` ou `port is already allocated` | Un autre programme tient le port : `docker ps`, `sudo ss -tlnp`, ou un autre port après `127.0.0.1:` |
| `The container name "/web" is already in use` | `docker rm -f web` |
| Le conteneur s'arrête aussitôt | `docker ps -a`, puis `docker logs <nom>` |
