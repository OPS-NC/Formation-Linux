# Le lab Vagrant

Deux VM VirtualBox décrites par un seul [`Vagrantfile`](../Vagrantfile), pour 2,5 Go de RAM au total. Il n'y a aucun script de provisionnement. Les VM démarrent nues et vous posez chaque paquet et chaque réglage à la main, au moment où la séquence en a besoin.

## Prérequis du poste

- VirtualBox et Vagrant installés, virtualisation activée dans le BIOS
- Processeur x86-64 (la box Alpine n'existe pas en ARM)
- 8 Go de RAM, 15 Go de disque libre

## Les machines

| VM | Box | Ressources | Rôle |
| --- | --- | --- | --- |
| `deb` | `bento/debian-13` | 2 vCPU, 2 Go, 2 disques de 1 Go en plus du disque système | Machine de travail |
| `alp` | `boxomatic/alpine-3.24` | 1 vCPU, 512 Mo | Comparaison Alpine, puis cible SSH et serveur web |

Compte sur les deux VM : `vagrant`, mot de passe `vagrant`, `sudo` sans mot de passe.

## Le réseau

```text
                    Internet
                       |
              NAT VirtualBox (10.0.2.0/24)
              |                         |
         eth0 | 10.0.2.15          eth0 | 10.0.2.15
          +---+---+                 +---+---+
          |  deb  |                 |  alp  |
          +---+---+                 +---+---+
         eth1 | .10                eth1 | .20
              |                         |
     ---------+------------+------------+---------
              Host-only 192.168.56.0/24
                           |
                    votre poste (.1)
```

| Réseau | Adresses | Usage |
| --- | --- | --- |
| NAT | VM en 10.0.2.15, passerelle 10.0.2.2, DNS 10.0.2.3 | Accès Internet et `vagrant ssh`. Chaque VM a son propre NAT, d'où la même adresse partout |
| Host-only | poste = .1, `deb` = .10, `alp` = .20 | Réseau des exercices |

Deux règles pour les deux jours :

- `eth0` est le lien de Vagrant. On la lit, on ne modifie sa configuration persistante qu'au TP final, snapshot pris.
- `eth1` de `deb` est branchée mais sans adresse : vous la configurerez le jour 2.

## Commandes Vagrant

À lancer sur le poste, dans le dossier du `Vagrantfile`.

| Besoin | Commande |
| --- | --- |
| Démarrer le lab | `vagrant up` |
| État des VM | `vagrant status` |
| Ouvrir une session | `vagrant ssh deb`, `vagrant ssh alp` |
| Redémarrer en relisant le Vagrantfile | `vagrant reload deb` |
| Éteindre | `vagrant halt` |
| Point de sauvegarde | `vagrant snapshot save deb avant-tp` |
| Lister les sauvegardes | `vagrant snapshot list deb` |
| Retour arrière | `vagrant snapshot restore deb avant-tp` |
| Repartir de zéro | `vagrant destroy -f`, puis `vagrant up` |

Le lab est jetable. Prenez un snapshot avant chaque manipulation risquée, faites un `restore` en cas de casse.

## Premier démarrage

```bash
git clone https://github.com/OPS-NC/Formation-Linux.git   # dépôt privé : accès ou archive fournis par le formateur
cd Formation-Linux
vagrant up
vagrant ssh deb
```

Vérifiez dans `deb` que les deux disques de 1 Go sont là :

```bash
lsblk
```

```text
NAME                        MAJ:MIN RM  SIZE RO TYPE MOUNTPOINTS
sda                           8:0    0   64G  0 disk
├─sda1                        8:1    0  976M  0 part /boot
├─sda2                        8:2    0    1K  0 part
└─sda5                        8:5    0   63G  0 part
  ├─debian--13--vg-root     254:0    0   60G  0 lvm  /
  └─debian--13--vg-swap_1   254:1    0    3G  0 lvm  [SWAP]
sdb                           8:16   0    1G  0 disk
sdc                           8:32   0    1G  0 disk
```

> Les lettres peuvent être dans un autre ordre et changer d'un démarrage à l'autre : le disque système de 64 Go s'appelle parfois `sdb` ou `sdc`. Reconnaissez toujours un disque à sa taille.

## Comment les disques sont gérés

Les disques supplémentaires sont des fichiers `.vagrant/disks/deb-dataN.vdi`. Le `Vagrantfile` ne crée et ne branche un disque que si son fichier n'existe pas. Conséquences :

- changer une taille dans `:disks` n'a aucun effet sur un disque déjà créé ;
- restaurer un snapshot pris avant l'ajout d'un disque débranche ce disque, et `vagrant reload` ne le rebranche pas. Il faut donc ajouter le disque d'abord, prendre le snapshot ensuite ;
- `vagrant destroy` supprime les disques avec la VM. Si un fichier subsiste dans `.vagrant/disks/`, supprimez-le avant de relancer `vagrant up`.

## Repli : Alpine sans box

Si la box Alpine ne démarre pas, Alpine peut tourner en conteneur système Incus dans `deb` :

```bash
sudo apt update
sudo apt install incus
sudo incus admin init --minimal
sudo incus launch images:alpine/3.24 alp
sudo incus exec alp -- ash
```

OpenRC y fonctionne, contrairement à l'image Docker `alpine` qui ne couvre que APK. `alp` porte alors l'adresse donnée par le pont Incus (`sudo incus list`), à substituer à 192.168.56.20. On y travaille en root : ni compte `vagrant`, ni `sudo`, ni Bash, ni serveur SSH au départ. Pour la séquence SSH : `apk add openssh`, puis `rc-service sshd start`.
