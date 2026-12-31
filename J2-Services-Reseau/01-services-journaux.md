# J2 · 1. Services et journaux

**Durée :** 45 min · **VM :** `deb`, `alp`

**Objectif :** démarrer, arrêter, activer un service et lire ses journaux, sous systemd comme sous OpenRC.

## Avant de commencer

```bash
vagrant up
vagrant snapshot save deb j2-depart
```

Ce snapshot est le point de départ du TP du jour 2. Prenez-le avant toute manipulation.

## Le PID 1

Le noyau ne lance qu'un programme, l'init, qui porte le numéro de processus 1 et démarre tout le reste.

| Init | Principe | Journaux |
| --- | --- | --- |
| SysVinit (historique) | Scripts `/etc/init.d`, niveaux numérotés | Fichiers dans `/var/log` |
| systemd (`deb`) | Unités, dépendances, démarrage parallèle | Journal intégré, `journalctl` |
| OpenRC (`alp`) | Scripts `/etc/init.d`, niveaux nommés (`boot`, `default`) | Pas de journal propre, `/var/log/messages` |

```bash
ps -p 1 -o comm=         # sur deb
ps -o pid,comm | head -2 # sur alp
```

Sur `alp`, le PID 1 est l'`init` de BusyBox, qui passe aussitôt la main à OpenRC.

Un service démarré tourne maintenant. Un service activé sera lancé au prochain démarrage. L'un n'implique pas l'autre.

## systemd, sur `deb`

```bash
systemctl status ssh
systemctl cat ssh                 # le fichier d'unité
systemctl --failed
sudo systemctl restart ssh        # arrêt puis démarrage
sudo systemctl reload ssh         # relit la configuration, sans coupure
systemctl is-active ssh
systemctl is-enabled ssh
```

`enable --now` active et démarre ; `disable --now` désactive et arrête.

```bash
sudo journalctl -u ssh            # un service
sudo journalctl -f                # suivre en direct
sudo journalctl -b                # depuis le démarrage
sudo journalctl -p err            # erreurs et plus grave
sudo journalctl -u ssh --since "10 min ago"
```

Quand un service est en panne, commencez par `systemctl status`, puis lisez `journalctl -u`.

Sans `sudo`, un utilisateur hors des groupes `adm` et `systemd-journal` ne voit que ses propres messages.

> Debian 13 n'installe pas rsyslog par défaut : pas de `/var/log/syslog`, tout passe par `journalctl`.

## OpenRC, sur `alp`

```bash
sudo apk add nginx
sudo rc-service nginx start
sudo rc-update add nginx default
rc-update show
rc-status
curl -I http://localhost
```

La réponse est `404 Not Found`, car la configuration livrée par Alpine renvoie 404 partout. Un 404 prouve que nginx répond.

```bash
sudo tail /var/log/messages
sudo ls /var/log/nginx
```

> Si `alp` n'a pas redémarré depuis le changement de fuseau horaire du jour 1, `/var/log/messages` est encore en heure UTC, soit 11 h de retard sur `date`. Un `vagrant reload alp` le remet à l'heure locale.

## TP : suivre un arrêt (10 min)

Sur `deb` :

1. Arrêtez `cron`.
2. Retrouvez l'événement et son heure dans le journal.
3. `cron` sera-t-il lancé au prochain démarrage ? Prouvez-le sans redémarrer.
4. Relancez-le.

Sur `alp`, refaites les quatre étapes avec `crond`.

Complétez la table :

| Geste | systemd | OpenRC |
| --- | --- | --- |
| Démarrer | | |
| État d'un service | | |
| Activer au démarrage | | |
| Désactiver | | |
| Lister ce qui est activé | | |
| Lire les journaux | | |

---

Suite : [2. Configuration réseau](02-reseau.md) · Corrigé : [jour 2](../corriges/jour-2.md#1-services-et-journaux)
