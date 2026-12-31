# J3 · 5. Scripts et tâches planifiées

**Durée :** 1 h 15 · **VM :** `roc`

**Objectif :** écrire un script de sauvegarde qui signale ses erreurs, et le faire lancer par systemd toutes les nuits.

## Décider : `if` (15 min)

Au jour 1, votre script enchaînait des commandes. Il lui manque la capacité de réagir.

Toute commande rend un code : 0 pour un succès, autre chose pour un échec. `if` regarde ce code, et rien d'autre.

```bash
if grep -q vagrant /etc/passwd; then
    echo "Le compte existe"
else
    echo "Compte absent"
fi
```

`[[ ... ]]` est une commande de test :

| Test | Vrai si |
| --- | --- |
| `[[ -f fichier ]]` | C'est un fichier ordinaire |
| `[[ -d répertoire ]]` | C'est un répertoire |
| `[[ -z "$X" ]]` | La variable est vide |
| `[[ "$A" == "$B" ]]` | Textes identiques |
| `[[ $N -gt 10 ]]` | Nombre supérieur à 10 (`-lt`, `-ge`, `-le`, `-eq`) |

```bash
mkdir -p /tmp/a && echo "créé"       # && : seulement si la commande réussit
ls /inexistant || echo "absent"      # || : seulement si elle échoue
```

> **Piège :** les espaces autour des crochets sont obligatoires. `[[-d /etc]]` répond `command not found`.

## Répéter : `for` et `while` (10 min)

```bash
for SERVICE in sshd crond nginx; do
    echo "$SERVICE : $(systemctl is-active "$SERVICE")"
done

grep nologin /etc/passwd | cut -d: -f1 | while read -r COMPTE; do
    echo "Compte de service : $COMPTE"
done
```

Mettez toujours vos variables entre guillemets doubles. Sans eux, un nom de fichier qui contient une espace devient deux arguments.

## Le script de sauvegarde (20 min)

| Écriture | Sens |
| --- | --- |
| `$1`, `$2` | Premier et deuxième arguments |
| `$#` | Nombre d'arguments |
| `$0` | Nom du script |
| `exit 1` | Terminer en signalant une erreur |
| `>&2` | Écrire sur la sortie d'erreur |

Créez `/usr/local/bin/sauvegarde.sh` avec `sudo nano` :

```bash
#!/bin/bash
# Usage : sauvegarde.sh <répertoire>
# Archive le répertoire dans /var/backups/lab et garde les 5 dernières archives.

DEST=/var/backups/lab
GARDER=5

if [[ $# -ne 1 || ! -d "$1" ]]; then
    echo "Usage : $0 <répertoire>" >&2
    exit 1
fi

NOM=$(basename "$1")
ARCHIVE="$DEST/$NOM-$(date +%F-%H%M%S).tar.gz"

mkdir -p "$DEST"

if ! tar -czf "$ARCHIVE" -C "$(dirname "$1")" "$NOM"; then
    echo "Échec de l'archive $ARCHIVE" >&2
    exit 2
fi
echo "Archive créée : $ARCHIVE"

# Les plus récentes d'abord, on supprime à partir de la 6e
ls -1t "$DEST/$NOM"-*.tar.gz | tail -n +$((GARDER + 1)) | while read -r VIEILLE; do
    rm "$VIEILLE"
    echo "Supprimée : $VIEILLE"
done
```

```bash
sudo chmod 755 /usr/local/bin/sauvegarde.sh
bash -n /usr/local/bin/sauvegarde.sh          # vérifie la syntaxe, sans exécuter
sauvegarde.sh; echo "code $?"
sudo /usr/local/bin/sauvegarde.sh /etc/nginx; echo "code $?"
sudo ls -l /var/backups/lab
```

Le chemin complet est nécessaire avec `sudo` : sur Rocky, `sudo` n'utilise pas votre `PATH` mais le sien (`secure_path`), où `/usr/local/bin` ne figure pas.

`bash -x` affiche chaque commande avant de l'exécuter, avec ses variables remplacées. C'est le premier outil pour comprendre un script qui se trompe.

Lancez la sauvegarde sept fois avec une boucle `for`, en espaçant d'une seconde (`sleep 1`). Combien reste-t-il d'archives ?

**Une sauvegarde n'existe que si on sait la relire :**

```bash
ARCHIVE=$(sudo ls -1t /var/backups/lab | head -n 1)
sudo tar -tzf /var/backups/lab/$ARCHIVE | head                 # lister
mkdir -p ~/restauration
sudo tar -xzf /var/backups/lab/$ARCHIVE -C ~/restauration      # extraire ailleurs
sudo diff -r /etc/nginx ~/restauration/nginx && echo "identique"
```

Celle-ci reste sur la même machine que l'original. Une vraie sauvegarde part ailleurs, avec le `rsync` d'hier par exemple.

## Planifier (30 min)

### cron, l'outil historique

Une ligne par tâche, avec cinq champs de date :

```text
# minute  heure  jour  mois  jour-semaine  commande
30        2      *     *     *             /usr/local/bin/sauvegarde.sh /etc/nginx
*/15      *      *     *     *             toutes les 15 minutes
0         8      *     *     1             chaque lundi à 8 h
```

`crontab -e` modifie la vôtre, `crontab -l` l'affiche, `sudo crontab -e` modifie celle de root. cron existe partout, y compris sur `alp`. Mais il ne garde pas la sortie des commandes : il l'envoie par courrier local, que personne ne lit. Et une tâche prévue pendant que la machine est éteinte est perdue.

### Un service et un timer systemd

Un service dit quoi faire, un timer dit quand. Créez `/etc/systemd/system/sauvegarde.service` :

```text
[Unit]
Description=Sauvegarde de la configuration nginx

[Service]
Type=oneshot
ExecStart=/usr/local/bin/sauvegarde.sh /etc/nginx
```

`oneshot` : le programme fait son travail puis se termine. Testez le service seul :

```bash
sudo systemctl daemon-reload
sudo systemctl start sauvegarde.service
sudo journalctl -u sauvegarde -n 5
```

Créez `/etc/systemd/system/sauvegarde.timer`, même nom, autre extension :

```text
[Unit]
Description=Sauvegarde toutes les nuits

[Timer]
OnCalendar=*-*-* 02:30:00
Persistent=true

[Install]
WantedBy=timers.target
```

`Persistent=true` rattrape au démarrage une exécution manquée.

```bash
systemd-analyze calendar '*-*-* 02:30:00'
sudo systemctl daemon-reload
sudo systemctl enable --now sauvegarde.timer
systemctl list-timers sauvegarde.timer
```

On active le **timer**, pas le service.

### Exercice (10 min)

1. Changez l'horaire en « toutes les minutes » (`*:0/1`). Quelles commandes faut-il relancer ? Suivez les exécutions avec `sudo journalctl -fu sauvegarde`.
2. Remplacez `/etc/nginx` par `/etc/nginxx` dans le service. Où voit-on l'échec ? Que renvoie `systemctl --failed` ?
3. Réparez, et remettez l'horaire de nuit.

---

Suite : [TP du jour 3](TP-jour-3.md) · Corrigé : [jour 3](../corriges/jour-3.md#5-scripts-et-tâches-planifiées)
