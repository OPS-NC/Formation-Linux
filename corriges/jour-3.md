# Corrigés · Jour 3

Les sorties sont indicatives : versions, tailles et numéros varient d'un poste à l'autre.

## 1. Rocky Linux et DNF

| Question | `deb` | `roc` |
| --- | --- | --- |
| Version, noyau | Debian 13, 6.12 | Rocky Linux 10.1, 6.12 |
| Système de fichiers de `/` | ext4 | XFS |
| Racine sur LVM ? | Oui | Non, partition `sda3` |
| Démarrage | BIOS, table MBR | UEFI, table GPT, partition `/boot/efi` en FAT |
| Noms des interfaces | `eth0`, `eth1` | `enp0s3`, `enp0s8` |
| Outil qui gère le réseau | ifupdown | NetworkManager |
| Ce que désigne `/bin/sh` | `dash` | `bash` |
| Groupe d'administration | `sudo` | `wheel` |
| Nombre de paquets | Environ 340 | Environ 660 |

Sur `roc`, `sh -c 'a=(un deux); echo ${a[1]}'` affiche donc `deux`. Un script en `#!/bin/sh` écrit sur Rocky peut échouer sur Debian.

XFS s'agrandit mais ne se réduit pas : on prévoit les tailles en conséquence.

## 2. Processus et ressources

**L'arbre.** `systemd` (1) → `sshd` → `sshd-session` → `sshd-session` → `bash` → `ps`.

**Le programme récalcitrant**

1. Rien : le script ignore `TERM`, et `sleep` a hérité de ce réglage.
2. `kill -9 $!`, ou `kill -9` suivi du PID. Le programme n'est pas consulté.
3. Sans `sudo` : `Operation not permitted`, on n'envoie de signaux qu'à ses propres processus. Avec `sudo pkill crond`, `crond` s'arrête et **ne revient pas**. Avec `-9`, systemd le relance au bout de 30 secondes :

   ```text
   Restart=on-failure
   RestartUSec=30s
   ```

   `TERM` est un arrêt propre, donc pas un échec. Mourir par `KILL` en est un. Pour arrêter un service, on passe de toute façon par `systemctl stop`.

**La surcharge.** Trois `yes` pour deux processeurs. Le processus en gentillesse 19 tombe à quelques pour cent, les deux autres gardent chacun un processeur. `load average` monte vers 3, mais lentement : c'est une moyenne.

## 3. Réseau et pare-feu

**Avant l'ouverture**, depuis `alp` : le `ping` passe, `ss -tlnp` sur `roc` montre nginx sur `0.0.0.0:80`, et `nc` répond `Host is unreachable`. Ni l'adresse ni le service ne sont en cause.

**Exercice**

1. Le port 9090. C'est `systemd` qui écoute, et il lancerait cockpit à la première connexion :

   ```bash
   sudo firewall-cmd --info-service=cockpit
   sudo ss -tlnp | grep 9090
   sudo firewall-cmd --permanent --remove-service=cockpit
   sudo firewall-cmd --reload
   sudo systemctl disable --now cockpit.socket
   ```

2. ```bash
   sudo firewall-cmd --permanent --remove-service=http
   # ... ajouter la règle riche de l'énoncé ...
   sudo firewall-cmd --reload
   ```

   `alp` obtient la page, le poste reçoit un refus. Pour revenir en arrière, la même règle avec `--remove-rich-rule`, puis `--permanent --add-service=http` et `--reload`.

3. La session en cours survivrait, parce que firewalld laisse passer les connexions déjà établies. Mais plus personne ne pourrait en ouvrir une nouvelle, `vagrant ssh` compris. C'est la règle du jour 2 : garder une session ouverte et tester l'accès avant de la fermer.

## 4. SELinux

| Panne | Trace | Correctif |
| --- | --- | --- |
| nginx ne prend pas le port 8085 | `{ name_bind } ... src=8085 ... unreserved_port_t` | `semanage port -a -t http_port_t -p tcp 8085` |
| 403 après `mv` | `{ read } ... user_home_t` | `restorecon`, insuffisant ici |
| 403 après `restorecon` | `{ getattr }` ou `{ read } ... var_t` | `semanage fcontext -a`, puis `restorecon` |

`restorecon` a donné `var_t`, le type prévu pour `/srv` : il applique la politique, il ne devine pas ce que vous voulez en faire.

Avec `cp` au lieu de `mv`, le fichier aurait pris directement le type du répertoire d'arrivée. `mv` déplace le fichier tel quel, étiquette comprise.

## 5. Scripts et tâches planifiées

**Boucle**

```bash
for I in 1 2 3 4 5 6 7; do
    sudo /usr/local/bin/sauvegarde.sh /etc/nginx
    sleep 1
done
sudo ls /var/backups/lab
```

Cinq archives, avec une ligne `Supprimée` à partir de la sixième exécution.

**Timer**

1. `sudo systemctl daemon-reload` après chaque modification du fichier. `list-timers` montre aussitôt la nouvelle échéance.
2. Dans le journal, `Usage : ...` puis `status=1/FAILURE`, et `systemctl --failed` cite `sauvegarde.service`. C'est le `exit 1` du script qui permet à systemd de savoir. Un script qui affiche une erreur mais rend 0 passerait pour une réussite.
3. Corriger le chemin et l'horaire, `daemon-reload`, `sudo systemctl start sauvegarde`, puis `systemctl --failed` doit être vide.
