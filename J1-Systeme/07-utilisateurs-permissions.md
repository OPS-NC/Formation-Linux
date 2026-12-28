# J1 · 7. Arborescence, utilisateurs et permissions

**Durée :** 1 h 15, validation du TP comprise · **VM :** `deb`, `alp`

**Objectif :** savoir où se trouve quoi, et donner à chacun les droits nécessaires, pas plus.

## L'arborescence

| Répertoire | Contenu |
| --- | --- |
| `/etc` | Configuration, en fichiers texte |
| `/var` | Données qui changent : journaux, caches, bases, sites web |
| `/home`, `/root` | Répertoires personnels, et celui de root |
| `/usr` | Programmes et bibliothèques. `/bin`, `/sbin` et `/lib` y renvoient sous Debian |
| `/tmp` | Fichiers temporaires, en mémoire sous Debian 13 : vidés au redémarrage |
| `/srv` | Données servies par la machine |
| `/opt` | Logiciels hors gestionnaire de paquets |
| `/boot` | Noyau et chargeur de démarrage |
| `/dev` | Périphériques, vus comme des fichiers |
| `/proc`, `/sys` | Vue sur le noyau, rien n'est sur le disque |
| `/run` | État des services depuis le démarrage |
| `/mnt`, `/media` | Montages manuels, montages amovibles |

```bash
ls -ld /bin /tmp
findmnt /tmp
cat /proc/loadavg
```

## Les types de fichiers

Le premier caractère de `ls -l` :

| Signe | Type | Exemple |
| --- | --- | --- |
| `-` | Fichier ordinaire | `/etc/passwd` |
| `d` | Répertoire | `/etc` |
| `l` | Lien symbolique | `/bin` |
| `b` | Périphérique bloc | `/dev/sda` |
| `c` | Périphérique caractère | `/dev/null` |
| `s` | Socket | `/run/systemd/notify` |
| `p` | Tube nommé | créé par `mkfifo` |

L'extension d'un fichier ne renseigne pas sur son type. `file <fichier>` regarde le contenu.

## Utilisateurs et groupes

| Fichier | Contenu |
| --- | --- |
| `/etc/passwd` | Comptes : nom, UID, GID, répertoire, shell. Lisible par tous |
| `/etc/shadow` | Empreintes des mots de passe. Lisible par root seulement |
| `/etc/group` | Groupes et membres |

```bash
sudo adduser alice               # crée le compte, pose les questions
sudo addgroup projet
sudo usermod -aG projet alice
id alice
su - alice                       # devenir alice, avec SON mot de passe
sudo -u alice whoami             # agir en tant qu'alice, avec VOTRE droit sudo
```

> **Pièges :** `usermod -G` sans `-a` remplace tous les groupes secondaires. Un nouveau groupe n'est pris en compte qu'à la prochaine connexion.

Utilisez `sudo` pour une action précise, pas pour travailler en permanence.

## Permissions

```text
-rw-r-----  1 alice projet  120 rapport.txt
 \_/\_/\_/
  |  |  +-- autres        : ---  0
  |  +----- groupe projet : r--  4
  +-------- alice         : rw-  6      soit 640
```

| Droit | Valeur | Sur un fichier | Sur un répertoire |
| --- | --- | --- | --- |
| `r` | 4 | Lire | Lister les noms |
| `w` | 2 | Modifier | Créer, renommer, supprimer des entrées |
| `x` | 1 | Exécuter | Traverser |

Supprimer un fichier dépend donc des droits du répertoire, pas de ceux du fichier. Donnez le minimum de droits, puis ajoutez si besoin. Jamais `chmod 777`.

```bash
chmod 640 rapport.txt
chmod g+w,o-r rapport.txt
sudo chown alice:projet rapport.txt
umask                            # droits retirés à la création
```

Trois bits spéciaux :

| Bit | Octal | Effet | Exemple |
| --- | --- | --- | --- |
| SUID | 4000 | Le programme tourne avec l'identité du propriétaire | `/usr/bin/passwd` |
| SGID | 2000 | Sur un répertoire : les fichiers créés héritent du groupe | Répertoire partagé |
| Sticky | 1000 | Seul le propriétaire d'un fichier peut le supprimer | `/tmp` |

```bash
ls -l /usr/bin/passwd
ls -ld /tmp
```

### Exercice : lire et calculer (10 min)

1. Traduisez en octal : `rwxr-xr-x`, `rw-------`, `rwxrws---`.
2. Traduisez en lettres : `644`, `750`, `1777`.
3. `bob` peut-il lire `/home/alice/note.txt` si le fichier est en `644` et `/home/alice` en `700` ? Vérifiez.
4. Quel droit faut-il retirer à un répertoire pour qu'on puisse y ouvrir un fichier dont on connaît le nom, sans pouvoir en lister le contenu ?

## Point Alpine

`adduser` et `addgroup` y viennent de BusyBox. Même nom, autres options, et pas de `usermod`.

| Geste | Debian | Alpine |
| --- | --- | --- |
| Créer un compte | `adduser alice` | `adduser alice` |
| Ajouter à un groupe | `usermod -aG projet alice` | `addgroup alice projet` |
| Groupe d'administration | `sudo` | `wheel` |
| Élévation de droits | `sudo` | `doas` (`sudo` est aussi présent dans notre box) |

**À faire, il resservira demain :** sur `alp`, créez le compte `formation` et retenez son mot de passe.

```bash
sudo adduser formation
id formation
```

## TP du jour 1

Terminez les étapes 5 et 6 du [TP du jour 1](TP-jour-1.md), puis passez la grille de validation.

---

Suite : [TP du jour 1](TP-jour-1.md) · Corrigé : [jour 1](../corriges/jour-1.md#7-utilisateurs-et-permissions)
