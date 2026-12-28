# J1 · 2. Installation des deux VM

**Durée :** 1 h 15 · **VM :** `deb`, `alp`

**Objectif :** comprendre les choix d'une installation (partitions, comptes, réseau) et les retrouver sur un système déjà installé.

## Les choix de l'installateur (démonstration)

### Debian 13, image netinst

| Écran | Choix | Conséquence |
| --- | --- | --- |
| Partitionnement | Guidé ou manuel, `/home` séparé ou non, LVM ou non | Difficile à changer ensuite, sauf avec LVM |
| Swap | Partition ou volume dédié | Mémoire de débordement |
| Compte root | Mot de passe root, ou laissé vide | Vide : root est verrouillé et le premier utilisateur reçoit `sudo` |
| Tâches | Bureau, serveur SSH, utilitaires | Sur un serveur : SSH et utilitaires seulement |

### Alpine, `setup-alpine`

Un script pose les questions en mode texte : clavier, nom d'hôte, interface réseau, mot de passe root, fuseau horaire, miroir, serveur SSH, disque. Le mode `sys` installe le système sur le disque, comme une installation classique ; les autres modes le laissent en mémoire.

## Vagrant remplace l'installation

Une box est une image de VM déjà installée par quelqu'un d'autre. Vagrant la copie, lui donne un nom, des ressources et un réseau d'après le `Vagrantfile`.

Ouvrez le [`Vagrantfile`](../Vagrantfile) et répondez :

1. Quelle ligne donne 2 Go de RAM à `deb` ?
2. Quel réglage fait que `eth1` n'a pas d'adresse sur `deb` ?
3. Combien de disques supplémentaires possède `deb` ? Et `alp` ?

Les commandes à connaître sont dans le [guide du lab](../lab/README.md#commandes-vagrant).

## TP : autopsie des deux systèmes (25 min)

Quelqu'un a répondu aux questions de l'installateur à votre place. Retrouvez ses réponses : elles ont laissé des traces dans `/etc/fstab`, `/etc/passwd` et `/etc/network/interfaces`.

Ouvrez deux terminaux :

```bash
vagrant ssh deb
```

```bash
vagrant ssh alp
```

Remplissez la [fiche d'autopsie](../fiches/autopsie.md) avec ces commandes :

| Question | Sur `deb` | Sur `alp` |
| --- | --- | --- |
| Quelle version ? | `cat /etc/os-release`, `uname -r` | idem |
| Quelles partitions, quels systèmes de fichiers ? | `lsblk -f`, `findmnt`, `cat /etc/fstab` | idem |
| Y a-t-il du swap ? | `sudo swapon --show` | `cat /proc/swaps` |
| Quels comptes, quels droits ? | `id`, `getent passwd vagrant`, `sudo -l` | idem |
| Quelle configuration réseau ? | `ip -br addr`, `ip route` | `ip addr`, `ip route` (le `ip` de BusyBox ignore `-br`) |
| Nom d'hôte et fuseau | `hostnamectl`, `timedatectl` | `cat /etc/hostname`, `date` |
| Combien de paquets ? | `dpkg -l \| grep -c ^ii` | `apk info \| wc -l` |

Questions de synthèse :

1. Sur `deb`, la racine `/` est-elle directement sur une partition ? Qu'en déduisez-vous sur le choix fait à l'installation ?
2. Quel système n'a pas de swap ?
3. Quel rapport entre les nombres de paquets ? Quels choix l'expliquent ?

## TP : premiers réglages (10 min)

Sur `deb` :

```bash
sudo timedatectl set-timezone Pacific/Noumea
timedatectl
sudo apt update
apt list --upgradable
```

Sur `alp` :

```bash
sudo setup-timezone -i Pacific/Noumea
date
sudo apk update
apk version -l '<'
```

> **Attention :** ne lancez pas `apt full-upgrade` en salle si la bande passante est limitée. `apt update` ne télécharge que les index, `apt upgrade` met à jour les paquets.

Le nom d'hôte est déjà posé par Vagrant. Pour le changer sur une autre machine : `sudo hostnamectl set-hostname <nom>` sur Debian, `sudo setup-hostname <nom>` sur Alpine.

---

Suite : [3. Bash](03-bash.md) · Corrigé : [jour 1](../corriges/jour-1.md#2-installation)
