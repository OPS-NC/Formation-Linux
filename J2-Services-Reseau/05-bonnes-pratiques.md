# J2 · 5. Bonnes pratiques

**Durée :** 45 min · **VM :** `deb`, puis `alp`

**Objectif :** appliquer les réglages de base qui évitent la plupart des incidents, dans le bon ordre.

## Comptes et `sudo`

- Un compte nominatif par personne : on sait qui a fait quoi, et on peut retirer un accès.
- Pas de connexion directe en root.
- `sudo` trace chaque commande.

```bash
sudo adduser admin1
sudo usermod -aG sudo admin1
sudo -l -U admin1
sudo journalctl -t sudo -n 5
```

Une règle limitée à une commande :

```bash
sudo visudo -f /etc/sudoers.d/alice
```

```text
alice ALL=(root) /usr/bin/systemctl restart cron
```

```bash
sudo -l -U alice
```

`visudo` vérifie la syntaxe avant d'enregistrer. Une erreur dans un fichier sudoers édité sans lui peut priver tout le monde de `sudo`.

## Permissions

```bash
# Exécutables SUID : une liste courte et connue
sudo find / -xdev -perm -4000 -type f

# Fichiers modifiables par tous : à justifier un par un
sudo find / -xdev -perm -0002 -type f

# Droits de vos clés
ls -la ~/.ssh
```

`umask 027` : les nouveaux fichiers sont illisibles pour les « autres ». Testez-le dans votre session : créez un fichier et un répertoire, puis lisez leurs droits.

## Mises à jour

| Geste | Debian | Alpine |
| --- | --- | --- |
| Rafraîchir les index | `sudo apt update` | `sudo apk update` |
| Voir ce qui attend | `apt list --upgradable` | `apk version -l '<'` |
| Mettre à niveau | `sudo apt full-upgrade` | `sudo apk upgrade` |

- `unattended-upgrades` installe seul les correctifs de sécurité sur Debian.
- Un nouveau noyau n'est actif qu'après redémarrage. Avec `unattended-upgrades`, le fichier `/run/reboot-required` le signale.
- Une mise à niveau se prépare : snapshot ou sauvegarde, créneau, vérification des services après coup.

## TP : désactiver le mot de passe SSH sur `alp` (15 min)

Tout serveur exposé reçoit des essais de mots de passe en continu. Sans mot de passe, ils sont sans effet. Si vous faites les étapes dans le mauvais ordre, vous restez dehors. Testez le nouvel accès avant de fermer l'ancien, et gardez une session ouverte pendant tout changement de SSH ou de réseau.

1. Depuis `deb`, vérifiez que la clé fonctionne : `ssh alp hostname`.
2. Ouvrez une session `vagrant ssh alp` et **gardez-la ouverte** jusqu'à la fin.
3. Vérifiez que `sshd_config` lit bien le répertoire de compléments :

   ```bash
   grep -n '^Include' /etc/ssh/sshd_config
   ```

4. Créez `/etc/ssh/sshd_config.d/10-durcissement.conf` :

   ```text
   PasswordAuthentication no
   KbdInteractiveAuthentication no
   PermitRootLogin no
   ```

5. Validez la syntaxe et l'effet réel, puis rechargez :

   ```bash
   sudo sshd -t
   sudo sshd -T | grep -Ei '^(passwordauth|kbdinteractive|permitroot)'
   sudo rc-service sshd reload
   ```

6. Depuis `deb`, sans fermer la session de secours :

   ```bash
   ssh alp hostname                            # doit réussir
   ssh -o PubkeyAuthentication=no alp          # doit être refusé
   ```

> **Pièges :** `sshd` retient la première valeur lue pour chaque option. L'`Include` est en tête de `sshd_config` : votre fichier l'emporte donc sur la suite, qui contient ici `PermitRootLogin yes`. Mais un autre fichier lu avant le vôtre dans `sshd_config.d` gagnerait, d'où le préfixe `10-`. Seul `sshd -T` fait foi.

**Question.** Vous avez perdu votre clé `formation`. Comment revenir sur `alp` ?

---

Suite : [TP du jour 2](TP-jour-2.md) · Corrigé : [jour 2](../corriges/jour-2.md#5-bonnes-pratiques)
