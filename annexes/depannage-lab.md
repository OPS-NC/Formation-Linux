# Dépannage du lab

| Situation | Que faire |
| --- | --- |
| `vagrant ssh deb` ne répond plus (`eth0` cassée) | `ssh vagrant@192.168.56.10` depuis le poste, ou la console VirtualBox (compte `vagrant`), sinon restaurer le snapshot |
| `deb` démarre en mode de secours (`fstab` erroné) | Restaurer `avant-tp`. La console ne permet pas de réparer : le compte root est verrouillé, le mode secours refuse l'accès |
| `deb` reste figée sur un écran noir pendant un `sudo reboot`, surtout après une restauration de snapshot | Attendre une minute, puis `vagrant reload deb` depuis le poste : Vagrant force l'arrêt |
| `sda` n'est plus le disque système | Normal : les lettres changent d'un démarrage à l'autre. Se repérer à la taille avec `lsblk` |
| `command not found` pour `mkfs.ext4`, `swapon`, `fdisk`… sur `deb` | Ajouter `sudo` : ces programmes sont dans `/usr/sbin`, hors du `PATH` ordinaire |
| Accès SSH perdu sur `alp` | `vagrant ssh alp` fonctionne toujours : Vagrant utilise sa propre clé |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` depuis le poste | Normal après un `vagrant destroy` : `ssh-keygen -R 192.168.56.10` |
| Un disque supplémentaire manque dans `lsblk` | Voir [la gestion des disques](../lab/README.md#comment-les-disques-sont-gérés) |
| `vagrant up` échoue sur un disque déjà existant | Un ancien fichier subsiste dans `.vagrant/disks/`. Après un `vagrant destroy`, le supprimer |
| Mauvais disque formaté | Restaurer le snapshot, et relire `lsblk` avant `fdisk`, `mkfs` ou `dd` |
| Clavier américain dans la console | `vagrant` se tape `vqgrqnt` sur un clavier français |
