# Formateur · État de validation

Les deux jours ont été déroulés le 24 décembre 2026 sur un poste Linux x86-64, avec VirtualBox 7.2.6, Vagrant 2.4.9, `bento/debian-13` 202510.26.0 et `boxomatic/alpine-3.24` 20260930.0.1. Les commandes ont été exécutées dans les VM par des scripts, dans l'ordre des supports ; les saisies interactives (`nano`, `fdisk`, `adduser`, mots de passe) ont été simulées.

## Validé sous VirtualBox

| Point | Résultat |
| --- | --- |
| `vagrant up` | Les deux VM démarrent du premier coup, `eth0` et `eth1` partout, `/vagrant` monté sur les deux |
| Disques | Les deux disques de 1 Go, puis celui de 2 Go, sont créés, et présents après chaque snapshot, `reload` et `restore` |
| Restauration de `avant-tp` | Le disque de 2 Go est branché et vierge |
| XFCE | Session ouverte au clavier, type `x11`. 105 Mo téléchargés, environ 200 paquets |
| TP du jour 1 | Toute la grille, avant et après `reload`, et les trois prolongements |
| `fstab` erroné sans `nofail` | Mode secours au bout de 90 s, console inaccessible, snapshot indispensable |
| Accès par mot de passe | `ssh vagrant@192.168.56.10` et `.20` depuis le poste |
| Détour par le NAT | `deb` joint `alp` sans adresse sur `eth1` |
| Cinq pannes de l'atelier | Symptôme, diagnostic et remise en état |
| SSH | Clés, agent, `scp`, `sftp`, `rsync`, refus du mot de passe |
| TP final | Toute la grille après `vagrant reload`, `eth0` en statique et `resolv.conf` conservé compris |
| Six pannes du TP final | Symptôme et correctif |
| `vagrant destroy -f` | Les VM et les fichiers de `.vagrant/disks/` sont supprimés |
| Repli Alpine sous Incus | Conteneur lancé en 2 minutes environ, OpenRC et nginx fonctionnent |

## Particularités à connaître

- Les lettres des disques changent d'un démarrage à l'autre. Le disque système a été vu en `sda`, `sdb` et `sdc`.
- `dhcpcd` répare les pannes DNS tout seul, en deux minutes et demie environ (délai mesuré), à chaque annonce IPv6 du NAT. D'où le `pkill -STOP dhcpcd` des injections.
- L'IPv6 du NAT masque la perte de la route IPv4 si le poste a lui-même l'IPv6 : `apt update` continue de fonctionner.
- `sudo reboot` et `vagrant reload` peuvent se figer à l'arrêt dans une session issue d'une restauration de snapshot, systemd attendant indéfiniment. Cause non élucidée. `vagrant reload deb` s'en sort toujours, en forçant l'arrêt.

## Reste à vérifier

| Point | Pourquoi |
| --- | --- |
| Postes Windows et macOS Intel | Seul un hôte Linux a été testé. Sous Windows, Hyper-V ou WSL2 peuvent ralentir les VM : les désactiver |
| Durées des séquences | Un déroulé scripté ne mesure pas le temps d'un stagiaire |
| Démonstrations d'installation (netinst, `setup-alpine`) | Non rejouées |
| Débit de la salle | Dépend du lieu |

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
