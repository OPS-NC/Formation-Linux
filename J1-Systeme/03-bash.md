# J1 · 3. Bash

**Durée :** 1 h 15 · **VM :** `deb`

**Objectif :** être autonome en ligne de commande pour explorer un système et enchaîner des commandes.

Chaque bloc de 15 minutes se termine par des étapes de la chasse au trésor : 8 questions, une commande par réponse. Notez vos commandes dans `~/chasse.txt`.

## Bloc 1 · Se déplacer et s'aider

| Commande | Rôle |
| --- | --- |
| `pwd` | Où suis-je ? |
| `cd /etc`, `cd ..`, `cd -`, `cd` | Aller, remonter, revenir, rentrer chez soi |
| `ls -la` | Tout lister, fichiers cachés compris |
| `man ls`, `ls --help` | Documentation complète, résumé |
| `type cd` | Commande interne, alias ou programme ? |

Un chemin absolu part de `/` et reste valable de partout (`/etc/hosts`). Un chemin relatif part du répertoire courant (`../hosts`). `.` est ici, `..` au-dessus, `~` votre répertoire personnel.

`Tab` complète, la flèche haut rappelle, `Ctrl-R` cherche dans l'historique. `Ctrl-C` interrompt, `q` quitte `man` et `less`.

**Trésor 1.** `cd` est-il un programme ? Et `ls` ? Une seule commande pour les deux.

**Trésor 2.** Quelle option de `ls` trie par date de modification ? Trouvez-la dans `man ls` (`/` pour chercher).

## Bloc 2 · Manipuler des fichiers

```bash
mkdir -p ~/labo/a/b          # -p crée les répertoires intermédiaires
cd ~/labo
touch un.txt deux.txt trois.log
cp un.txt a/                 # copier un fichier
cp -r a copie                # copier un répertoire
mv deux.txt a/b/2.txt        # déplacer et renommer
rm trois.log
rm -r copie                  # supprimer un répertoire et son contenu
```

> **Attention :** il n'y a pas de corbeille. `rm` est définitif. Remplacez `rm` par `ls` pour voir ce qu'un joker désigne avant de supprimer.

Lire : `cat` (tout), `less` (page par page), `head -n 5`, `tail -n 5`, `tail -f` (suivre en direct). Éditer : `nano fichier`, puis `Ctrl-O` pour enregistrer et `Ctrl-X` pour quitter.

Les jokers sont développés par le shell, avant le lancement de la commande : `*` (n'importe quoi), `?` (un caractère), `[ab]` (un parmi).

**Trésor 3.** Listez les fichiers de `/etc` dont le nom se termine par `.conf`, en un seul `ls`.

## Bloc 3 · Chercher

`find` cherche des fichiers par leurs propriétés, `grep` cherche du texte dans leur contenu.

```bash
find /etc -name "*.conf"                 # par nom
find /etc -type d                        # répertoires seulement
find ~ -user vagrant -mtime -1           # à moi, modifiés depuis 1 jour
find ~/labo -name "*.txt" -exec ls -l {} \;

grep root /etc/passwd
grep -rin "listen" /etc/ssh 2>/dev/null  # récursif, sans casse, avec n° de ligne
grep -v nologin /etc/passwd              # lignes qui ne contiennent PAS
grep -E "^(root|vagrant)" /etc/passwd    # expression régulière étendue
```

**Trésor 4.** Listez les fichiers de plus de 1 Mo modifiés depuis 7 jours sous `/var`.

**Trésor 5.** Certains programmes s'exécutent avec les droits de leur propriétaire, souvent `root`, quel que soit l'utilisateur qui les lance : on les dit SUID. C'est ainsi que `passwd` vous laisse changer votre mot de passe, alors que seul `root` peut écrire dans `/etc/shadow`. Un `s` à la place du `x` les signale :

```bash
ls -l /usr/bin/passwd        # -rwsr-xr-x ... root root
```

Trouvez tous les fichiers SUID du système, en partant de `/`.

- Le critère de `find` est `-perm -4000` (4000 est le code du SUID, détaillé en [séquence 7](07-utilisateurs-permissions.md)).
- Vous n'avez pas le droit de lire tous les répertoires : ajoutez `2>/dev/null` à la fin pour jeter les messages d'erreur. Le bloc 4 explique cette écriture.

## Bloc 4 · Redirections et pipes

Chaque commande a une entrée (0), une sortie (1) et une sortie d'erreur (2).

| Écriture | Effet |
| --- | --- |
| `cmd > f` | Sortie vers `f`, qui est écrasé |
| `cmd >> f` | Sortie ajoutée à la fin de `f` |
| `cmd 2> f` | Erreurs vers `f` |
| `cmd > f 2>&1` | Sortie et erreurs vers `f` |
| `cmd < f` | `f` sert d'entrée |
| `cmd1 \| cmd2` | La sortie de l'une devient l'entrée de l'autre |

```bash
cut -d: -f1 /etc/passwd | sort | head -n 3
ls /etc | wc -l
echo "bonjour" | tr a-z A-Z
ls /etc | tee liste.txt | wc -l          # tee écrit ET laisse passer
```

**Trésor 6.** Combien de comptes utilisent chaque shell ? Le shell est le 7e champ de `/etc/passwd`.

**Trésor 7.** Extrayez les lignes contenant « error » du journal du démarrage (`sudo journalctl -b`) vers `~/erreurs.txt`, et les messages d'erreur de la commande elle-même vers `/dev/null`.

## Bloc 5 · Variables et premier script

```bash
PRENOM="Alice"               # pas d'espace autour du =
echo "Bonjour $PRENOM"       # guillemets doubles : la variable est remplacée
echo 'Bonjour $PRENOM'       # guillemets simples : texte littéral
AUJOURDHUI=$(date +%F)       # résultat d'une commande
echo $PATH                   # où le shell cherche les programmes
ls /inexistant; echo $?      # code retour : 0 = succès
export EDITOR=nano           # transmise aux programmes lancés
```

Pour rendre un réglage permanent, ajoutez-le à `~/.bashrc`, puis rechargez :

```bash
echo "alias ll='ls -lah'" >> ~/.bashrc
source ~/.bashrc
```

Votre premier script, `~/etat.sh` :

```bash
#!/bin/bash
MACHINE=$(hostname)
echo "Machine : $MACHINE"
echo "Noyau   : $(uname -r)"
echo "Comptes : $(wc -l < /etc/passwd)"
```

```bash
chmod +x ~/etat.sh
~/etat.sh
```

**Trésor 8.** Ajoutez au script une ligne affichant l'espace disponible sur `/` (indice : `df -h /`, `tail`, `tr -s ' '`, `cut`).

## Point Alpine

Sur `alp` :

```bash
echo $0
ls -l /bin/ls /bin/sh
```

`echo $0` affiche `-sh` : ce `sh` est `ash`, le shell de BusyBox (le tiret signale un shell de connexion). `ls` comme `sh` sont des liens vers BusyBox. Comparez les trois shells du lab avec un tableau, qui est une extension de Bash (un « bashisme ») :

```bash
bash -c 'a=(un deux); echo ${a[1]}'    # sur deb et alp
sh   -c 'a=(un deux); echo ${a[1]}'    # sur deb et alp
```

Sur Debian, `/bin/sh` n'est pas Bash non plus : c'est `dash`. `[[ ]]` y est refusé aussi, alors qu'`ash` l'accepte. Règle simple : un script en `#!/bin/sh` n'utilise ni `[[ ]]` ni tableaux ; s'il en a besoin, il annonce `#!/bin/bash`.

---

Suite : [4. Interface graphique](04-interface-graphique.md) · Corrigé : [jour 1](../corriges/jour-1.md#3-bash)
