# Formateur · État de validation

## Jours 1 et 2

Ces deux jours ont été déroulés le 24 décembre 2026 sur un poste Linux x86-64, avec VirtualBox 7.2.6, Vagrant 2.4.9, `bento/debian-13` 202510.26.0 et `boxomatic/alpine-3.24` 20260930.0.1. Les commandes ont été exécutées dans les VM par des scripts, dans l'ordre des supports ; les saisies interactives (`nano`, `fdisk`, `adduser`, mots de passe) ont été simulées.

### Validé sous VirtualBox

| Point | Résultat |
| --- | --- |
| `vagrant up` | Les deux VM démarrent du premier coup, `eth0` et `eth1` partout, `/vagrant` monté sur les deux |
| Disques | Les deux disques de 1 Go, puis celui de 2 Go, sont créés, et présents après chaque snapshot, `reload` et `restore` |
| Restauration de `avant-tp` | Le disque de 2 Go est branché et vierge |
| XFCE | Session ouverte au clavier, type `x11`. 105 Mo téléchargés, environ 200 paquets |
| TP du jour 1 | Toute la grille, avant et après `reload`, et les trois prolongements |
| `fstab` erroné sans `nofail` | Mode secours au bout de 90 s, console inaccessible, snapshot indispensable |
| Accès par mot de passe | `ssh vagrant@192.168.56.110` et `.20` depuis le poste |
| Détour par le NAT | `deb` joint `alp` sans adresse sur `eth1` |
| Cinq pannes de l'atelier | Symptôme, diagnostic et remise en état |
| SSH | Clés, agent, `scp`, `sftp`, `rsync`, refus du mot de passe |
| TP du jour 2 | Toute la grille après `vagrant reload`, `eth0` en statique et `resolv.conf` conservé compris |
| Six pannes du TP du jour 2 | Symptôme et correctif |
| `vagrant destroy -f` | Les VM et les fichiers de `.vagrant/disks/` sont supprimés |
| Repli Alpine sous Incus | Conteneur lancé en 2 minutes environ, OpenRC et nginx fonctionnent |

Rejoué le 31 décembre 2026 sur des VM neuves, après le changement d'adresses du lab : `vagrant up`, la démonstration des bits spéciaux, la configuration d'`eth1` et le TP du jour 2, vérifié après `vagrant reload`. Le reste des jours 1 et 2 n'a pas été rejoué : hors adresses, il n'a pas changé.

## Jours 3 et 4

Déroulés le 31 décembre 2026, avec `bento/rockylinux-10` 202512.01.0 (Rocky 10.1) et, sur le poste Ubuntu 26.04, Docker 29.10 et Compose 5.8. Même méthode : des scripts, dans l'ordre des supports.

| Point | Résultat |
| --- | --- |
| `vagrant up` | `deb` et `alp` seulement. `roc` attend `vagrant up roc` |
| DNF, `history undo`, EPEL | Conformes au support |
| Processus | Signaux, `renice`, reprise de `crond` après 30 s |
| `nmcli`, firewalld | Ouverture temporaire, permanente, règle riche, vérifiées depuis `alp` et le poste |
| SELinux | Les deux pannes et leurs correctifs |
| Script et timer | Rotation à cinq archives, restauration, échec visible dans `systemctl --failed` |
| TP du jour 3 | Toute la grille après `vagrant reload`, puis les six pannes et leurs correctifs |
| Séquences Docker | Constructions, cache, volumes, réseau, pile nginx et `bonjour` |
| TP final | Toute la grille, et les cinq pannes avec leurs correctifs |

## Particularités à connaître

- Les lettres des disques changent d'un démarrage à l'autre. Le disque système a été vu en `sda`, `sdb` et `sdc`.
- `dhcpcd` répare les pannes DNS tout seul, en deux minutes et demie environ (délai mesuré), à chaque annonce IPv6 du NAT. D'où le `pkill -STOP dhcpcd` des injections.
- L'IPv6 du NAT masque la perte de la route IPv4 si le poste a lui-même l'IPv6 : `apt update` continue de fonctionner.
- `eth1` de `deb` et `enp0s8` de `roc` sont sans adresse au démarrage : c'est voulu (`:auto_config => false`).
- `eth1` pouvait rester sans adresse malgré `ifup` : après un `ip addr flush`, ifupdown se croit toujours configuré, répond `already configured` et rend un code de succès. Le support fait désormais précéder la commande d'un `ifdown --force`.
- Le lab utilise `.110`, `.120` et `.130`. Les adresses `.10` et `.20`, très courantes dans les exemples Vagrant, entraient en conflit avec d'autres VM du même poste.
- `sudo reboot` et `vagrant reload` peuvent se figer à l'arrêt dans une session issue d'une restauration de snapshot, systemd attendant indéfiniment. Cause non élucidée. `vagrant reload deb` s'en sort toujours, en forçant l'arrêt.

## Reste à vérifier

| Point | Pourquoi |
| --- | --- |
| Postes Windows et macOS Intel | Seul un hôte Linux a été testé. Sous Windows, Hyper-V ou WSL2 peuvent ralentir les VM : les désactiver |
| Durées des séquences | Un déroulé scripté ne mesure pas le temps d'un stagiaire |
| Démonstrations d'installation (netinst, `setup-alpine`) | Non rejouées |
| Débit de la salle | Dépend du lieu |
| Installation de Docker sur Ubuntu 26.04 | Paquets présents dans les dépôts, mais installation non jouée : le poste de test avait Docker Engine de docker.com |
| Jour 4 avec les paquets Docker d'Ubuntu | Versions un peu plus anciennes : Docker 29.1, Compose 2.40 |

## Écarts avec le plan initial

| Plan | Dépôt | Raison |
| --- | --- | --- |
| Box `boxomatic/alpine-3.19` | `boxomatic/alpine-3.24` | Des boxes existent jusqu'à la version courante ; la 3.19 n'est plus suivie |
| Disques par `vm.disk` | Disques par `VBoxManage` | Avec `vm.disk`, `reload` échoue dès qu'un snapshot existe ([issue 13352](https://github.com/hashicorp/vagrant/issues/13352)) |
| Snapshot `avant-tp`, puis ajout du disque | Ajout du disque, puis snapshot | Restaurer ne débranche plus le disque |
| `xfce4 lightdm` | `xfce4 xfce4-terminal lightdm xserver-xorg` | Sans les paquets recommandés, ni serveur X ni terminal ne sont installés |
| `apt install lvm2` | Supprimé | Déjà présent : la racine de la box est sur LVM |
| `ip -br` sur `alp` | `ip addr` | L'option n'existe pas dans BusyBox |
| `[[ ]]` cité comme absent d'`ash` | Tableaux comme exemple | `ash` accepte `[[ ]]`, c'est `dash` qui le refuse |
| `journalctl` | `sudo journalctl` | `vagrant` n'est pas dans le groupe `adm` |
| `ifup eth1` | Précédé d'un `ip addr flush` | `ifup` échoue si l'adresse est déjà posée |
| Panne `scp` sans `openssh-sftp-server` | Supprimée | La box utilise `internal-sftp`, `scp` fonctionne |
| Durcissement SSH en deux lignes | `KbdInteractiveAuthentication no` en plus | Alpine continue sinon de proposer cette méthode |
| Pannes `eth1` constatées depuis `deb` | Constatées depuis `alp` | Depuis `deb`, le trafic peut repasser par le NAT |
