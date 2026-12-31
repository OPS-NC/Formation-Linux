# J2 · 4. SSH

**Durée :** 1 h 15 · **VM :** `deb` (client), `alp` (serveur)

**Objectif :** se connecter par clé, simplifier ses connexions avec un fichier de configuration et transférer des fichiers.

**Il vous faut :** le compte `formation` créé hier sur `alp`, et `alp` dans `/etc/hosts` de `deb`.

## Principes

Un client se connecte à un serveur, port 22, dans un canal chiffré. Deux vérifications ont lieu :

1. Le client vérifie le serveur. Son empreinte est comparée à celle mémorisée dans `~/.ssh/known_hosts`. À la première connexion, SSH vous demande de l'accepter.
2. Le serveur vérifie l'utilisateur, par mot de passe ou par clé.

Dans une paire de clés, la clé privée ne quitte jamais votre machine. La clé publique (`.pub`) se dépose sur les serveurs, dans `~/.ssh/authorized_keys`.

Depuis le poste :

```bash
vagrant ssh-config alp
ssh vagrant@192.168.56.120
```

`vagrant ssh` est un simple `ssh` avec une clé et un port choisis par Vagrant.

## Clés (20 min)

Sur `deb` :

```bash
ssh-keygen -t ed25519 -C "prenom@lab"
ls -l ~/.ssh
ssh-copy-id formation@192.168.56.120
ssh formation@192.168.56.120
```

Choisissez une phrase de passe : elle protège la clé privée si le fichier est volé.

Sur `alp`, dans la session ouverte :

```bash
cat ~/.ssh/authorized_keys
ls -la ~/.ssh
exit
```

`~/.ssh` doit être en `700`, `authorized_keys` en `600`. Sur `alp`, `ls` affiche `drwx--S---` pour `~/.ssh` : le `S` est un SGID hérité du répertoire personnel, sans conséquence. Avec des droits trop larges, le serveur ignore la clé sans le dire au client.

En cas de problème, le mode bavard dit quelles clés sont essayées et ce que le serveur accepte :

```bash
ssh -v formation@192.168.56.120
```

## Configuration du client (15 min)

`~/.ssh/config` sur `deb` :

```text
Host alp
    HostName 192.168.56.120
    User formation
    IdentityFile ~/.ssh/id_ed25519
```

```bash
chmod 600 ~/.ssh/config
ssh alp hostname
```

L'agent garde la clé déverrouillée le temps de la session :

```bash
eval "$(ssh-agent)"
ssh-add
ssh-add -l
ssh alp hostname                 # plus de phrase de passe
```

**Aperçu : `ProxyJump`.** Pour joindre une machine qui n'est accessible que par un rebond :

```text
Host interne
    HostName 10.10.0.5
    ProxyJump rebond
```

À lire seulement : `alp` ne peut pas servir de rebond dans ce lab, sa configuration contient `AllowTcpForwarding no`.

## Transferts (15 min)

```bash
echo "bonjour" > note.txt
scp note.txt alp:/tmp/
scp -r ~/labo alp:/tmp/
scp alp:/etc/os-release ./os-alp
```

```bash
sftp alp
```

```text
sftp> put note.txt /tmp/note2.txt
sftp> get /etc/hostname
sftp> bye
```

Pour des répertoires volumineux ou des copies répétées, `rsync` ne transfère que les différences :

```bash
rsync -av ~/labo/ alp:/tmp/labo/
```

## Côté serveur (15 min)

| | `deb` | `alp` |
| --- | --- | --- |
| Service | `ssh` | `sshd` |
| Configuration | `/etc/ssh/sshd_config` et `/etc/ssh/sshd_config.d/*.conf` | idem |
| Recharger | `sudo systemctl reload ssh` | `sudo rc-service sshd reload` |
| Journal | `sudo journalctl -u ssh` | `sudo grep sshd /var/log/messages` |

```bash
sudo sshd -t                     # la syntaxe est-elle valide ? (muet = oui)
sudo sshd -T | less              # la configuration réellement appliquée
```

**Exercice.** Sur `alp`, retrouvez dans le journal votre connexion par clé. Quelle information identifie la clé utilisée ? Comparez avec `ssh-keygen -lf ~/.ssh/id_ed25519.pub` sur `deb`.

---

Suite : [5. Bonnes pratiques](05-bonnes-pratiques.md) · Corrigé : [jour 2](../corriges/jour-2.md#4-ssh)
