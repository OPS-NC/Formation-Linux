# J3 · 2. Processus et ressources

**Durée :** 1 h · **VM :** `roc`

**Objectif :** savoir ce qui tourne, ce que cela consomme, et arrêter proprement un programme.

## Qu'est-ce qu'un processus ?

Un programme est un fichier sur le disque. Un processus est ce programme en cours d'exécution, avec un numéro (PID), un propriétaire, un parent (PPID) et de la mémoire. Le même programme peut donner dix processus.

```bash
ps                               # mes processus, dans ce terminal
ps aux | head                    # tous
ps -ef --forest | less           # l'arbre des parents et des enfants
pgrep -a nginx                   # chercher par nom
```

Retrouvez dans l'arbre la chaîne qui mène du PID 1 à votre commande `ps`.

La colonne `STAT` donne l'état :

| Lettre | État |
| --- | --- |
| `R` | En cours d'exécution, ou prêt à l'être |
| `S` | En attente d'un événement. L'état normal d'un service |
| `D` | Bloqué sur une entrée-sortie, souvent un disque. Ne répond pas aux signaux |
| `T` | Suspendu |
| `Z` | Zombie : terminé, mais son parent n'a pas encore lu son code retour |

## Premier plan, arrière-plan

```bash
sleep 600                        # occupe le terminal. Ctrl-Z le suspend
jobs
bg                               # il reprend, en arrière-plan
sleep 700 &                      # lancé directement en arrière-plan
jobs
fg %1                            # le n° 1 revient au premier plan. Ctrl-C l'arrête
```

Ces processus dépendent de votre session. Pour un programme qui doit tourner en permanence, on écrit un service systemd, pas un `&`.

## Les signaux

`kill` envoie un signal à un processus. Celui-ci peut le traiter à sa façon, sauf `KILL` et `STOP`.

| Signal | N° | Effet | Équivalent |
| --- | --- | --- | --- |
| `TERM` | 15 | Demande l'arrêt. Signal par défaut de `kill` | |
| `INT` | 2 | Interruption | `Ctrl-C` |
| `KILL` | 9 | Le noyau supprime le processus, sans lui laisser le temps de finir | |
| `HUP` | 1 | Pour beaucoup de services : relire la configuration | `systemctl reload` |
| `STOP`, `CONT` | 19, 18 | Suspendre, reprendre | `Ctrl-Z`, `fg` |

```bash
sleep 600 &
kill -STOP $!; ps -o pid,stat,comm -p $!
kill -CONT $!; ps -o pid,stat,comm -p $!
kill $!
```

`$!` est le PID du dernier processus lancé en arrière-plan.

> **Bon réflexe :** `kill` d'abord, on attend quelques secondes, `kill -9` seulement si rien ne bouge. Une base de données tuée par `-9` devra réparer ses fichiers au redémarrage.

### Exercice : le programme récalcitrant (10 min)

```bash
bash -c 'trap "" TERM; exec sleep 3000' &
```

1. Arrêtez-le avec `kill`. Que se passe-t-il ?
2. Arrêtez-le pour de bon.
3. Pouvez-vous tuer `crond` sans `sudo` ? Avec `sudo pkill crond`, revient-il au bout d'une minute ? Relancez-le, puis essayez `sudo pkill -9 crond`. Expliquez la différence avec `systemctl show crond -p Restart -p RestartUSec`.

## Mesurer les ressources (20 min)

```bash
uptime
nproc
free -h
top                              # q pour quitter, M trie par mémoire, P par processeur
```

**La charge.** `load average` donne trois moyennes, sur 1, 5 et 15 minutes : le nombre de processus qui tournent, attendent un processeur ou sont bloqués sur le disque. Elle se compare au nombre de processeurs, donné par `nproc`. Une charge de 2 remplit `roc`, mais laisse une machine de 16 cœurs presque inactive.

**La mémoire.** Lisez la colonne `available`, pas `free`. Linux garde en cache les fichiers déjà lus et rend cette mémoire dès qu'un programme en a besoin. Une valeur `free` basse est normale.

**Provoquez une surcharge :**

```bash
yes > /dev/null &
yes > /dev/null &
yes > /dev/null &
top
```

Laissez tourner une minute et relancez `uptime`. Puis baissez la priorité de l'un d'eux, avec son PID :

```bash
renice 19 <pid>
top
```

La gentillesse (`nice`) va de -20, prioritaire, à 19, qui passe après les autres. Un utilisateur ordinaire peut l'augmenter, pas la rebaisser.

Quel `yes` reçoit le moins de temps ? Terminez avec `pkill yes`.

## Qui utilise ce fichier, ce port ?

```bash
sudo ss -tlnp                    # quel processus écoute sur quel port
sudo lsof -i :80                 # qui utilise le port 80
sudo lsof +D /var/log/nginx      # qui a des fichiers ouverts dans ce répertoire
```

La dernière commande répond aussi à la question que pose `umount: target is busy`.

---

Suite : [3. Réseau et pare-feu](03-reseau-pare-feu.md) · Corrigé : [jour 3](../corriges/jour-3.md#2-processus-et-ressources)
