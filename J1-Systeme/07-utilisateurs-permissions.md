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
exit                             # redevenir vagrant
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

Le noyau cherche qui vous êtes, dans cet ordre : propriétaire, sinon membre du groupe, sinon autre. Il applique **un seul** des trois blocs. Chaque droit vaut un nombre, on additionne : `rw-` = 4 + 2 = 6.

| Droit | Valeur | Sur un fichier | Sur un répertoire |
| --- | --- | --- | --- |
| `r` | 4 | Lire | Lister les noms |
| `w` | 2 | Modifier | Créer, renommer, supprimer des entrées (avec `x`) |
| `x` | 1 | Exécuter | Traverser, pour atteindre ce qu'il contient |

Un répertoire est une liste de noms. Supprimer un fichier, c'est rayer un nom de cette liste : il faut le droit `w` sur le **répertoire**, et les droits du fichier ne comptent pas.

```bash
touch ~/rapport.txt
chmod 640 ~/rapport.txt          # en chiffres : les trois blocs d'un coup
chmod g+w,o-r ~/rapport.txt      # en lettres : on ajoute ou on retire
sudo chown alice:projet ~/rapport.txt
ls -l ~/rapport.txt
umask                            # droits retirés à la création
```

Donnez le minimum de droits, puis ajoutez si besoin. Jamais `chmod 777`.

## Les trois bits spéciaux

`rwx` laisse trois problèmes sans solution. Un bit supplémentaire répond à chacun :

| Problème | Bit | Se pose sur | Se voit |
| --- | --- | --- | --- |
| Un utilisateur doit faire **une** action réservée à root, comme changer son mot de passe | SUID | Un programme | `s` à la place du `x` du propriétaire |
| Dans un répertoire partagé, chaque fichier appartient au groupe de son auteur, pas à celui de l'équipe | SGID | Un répertoire | `s` à la place du `x` du groupe |
| Dans un répertoire ouvert à tous, chacun peut supprimer les fichiers des autres | Sticky | Un répertoire | `t` à la place du `x` des autres |

On les découvre un par un, en provoquant d'abord le problème. Il vous faut un deuxième compte :

```bash
sudo adduser bob
sudo usermod -aG projet bob
```

### 1. SUID : emprunter l'identité du propriétaire

Un programme tourne normalement avec **votre** identité. Avec le SUID, il tourne avec celle du **propriétaire du fichier**. Faites l'essai sur une copie de la commande `id`, qui affiche sous quel compte elle s'exécute :

```bash
sudo cp /usr/bin/id /usr/local/bin/monid
monid -u                         # 1000 : vous
sudo chmod u+s /usr/local/bin/monid
ls -l /usr/local/bin/monid       # -rwsr-xr-x 1 root root
monid -u                         # 0 : root, sans sudo
sudo rm /usr/local/bin/monid
```

`/usr/bin/passwd` fonctionne ainsi : il écrit pour vous dans `/etc/shadow`, et n'accepte que votre propre mot de passe. C'est aussi pourquoi un SUID mal placé est dangereux : sur `nano`, il permettrait à n'importe qui de modifier `/etc/shadow`, donc de prendre la machine.

### 2. SGID : partager avec son groupe

Préparez un répertoire réservé au groupe `projet` :

```bash
sudo mkdir /srv/essai
sudo chown root:projet /srv/essai
sudo chmod 770 /srv/essai
sudo -u alice touch /srv/essai/avant
sudo ls -l /srv/essai            # avant : alice alice
```

Le fichier porte le groupe personnel d'`alice`. `bob` n'y accède qu'au titre des « autres » : il peut le lire, pas le modifier. Ajoutez le SGID et recommencez :

```bash
sudo chmod g+s /srv/essai
ls -ld /srv/essai                # drwxrws---
sudo -u alice touch /srv/essai/apres
sudo ls -l /srv/essai            # apres : alice projet
```

Les nouveaux fichiers héritent du groupe du répertoire. `avant` n'a pas changé : le bit n'agit qu'à la création.

### 3. Sticky : chacun supprime ce qui est à lui

```bash
sudo -u bob rm -f /srv/essai/avant      # réussit : bob a w sur le répertoire
sudo chmod +t /srv/essai
ls -ld /srv/essai                       # drwxrws--T
sudo -u bob rm -f /srv/essai/apres      # Operation not permitted
sudo -u alice rm /srv/essai/apres       # réussit : c'est le sien
```

`/tmp` est l'exemple de référence : tout le monde y écrit, personne n'y efface les fichiers des autres.

### Lire et écrire ces bits

En chiffres, ils forment un quatrième chiffre, placé **devant** les trois autres. Là encore, on additionne :

```text
  2 7 7 0
  | | | +-- autres        : ---
  | | +---- groupe        : rwx
  | +------ propriétaire  : rwx
  +-------- bits spéciaux : SUID 4, SGID 2, sticky 1
```

| Mode | Affichage | Sens |
| --- | --- | --- |
| `4755` | `rwsr-xr-x` | SUID, comme `passwd` |
| `2770` | `rwxrws---` | SGID : répertoire d'équipe |
| `1777` | `rwxrwxrwt` | Sticky, comme `/tmp` |
| `3770` | `rwxrws--T` | SGID et sticky |

**Minuscule ou majuscule ?** Le bit spécial s'affiche à la place du `x`. Minuscule (`s`, `t`), le `x` est là aussi. Majuscule (`S`, `T`), il manque. `T` est normal dans `3770`, où les « autres » n'ont aucun droit. `S` sur un programme signale en général une erreur : il n'est pas exécutable.

Nettoyez : `sudo rm -r /srv/essai ~/rapport.txt`.

## Exercice : lire et calculer (10 min)

1. Traduisez en octal : `rwxr-xr-x`, `rw-------`, puis `rwxrws---`.
2. Traduisez en lettres : `644`, `750`, puis `1777`.
3. `bob` peut-il lire `/home/alice/note.txt` si le fichier est en `644` et `/home/alice` en `700` ? Vérifiez.
4. Quel droit faut-il retirer à un répertoire pour qu'on puisse y ouvrir un fichier dont on connaît le nom, sans pouvoir en lister le contenu ?
5. Quel bit spécial, et sur quoi, pour chaque besoin ? Un dossier `compta` dont les fichiers doivent tous appartenir au groupe `compta`. Un dossier de dépôt où chacun ne supprime que ses propres fichiers. Le programme `ping`, s'il devait ouvrir une connexion réservée à root.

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

`alice`, `bob` et `projet` existent déjà : il reste à créer `carol`. Terminez les étapes 5 et 6 du [TP du jour 1](TP-jour-1.md), puis passez la grille de validation.

---

Suite : [TP du jour 1](TP-jour-1.md) · Corrigé : [jour 1](../corriges/jour-1.md#7-utilisateurs-et-permissions)
