# Corrigé · TP du jour 2

[Énoncé](../J2-Services-Reseau/TP-jour-2.md)

## 1. Réseau local

`/etc/network/interfaces.d/eth1` :

```text
auto eth1
iface eth1 inet static
    address 192.168.56.110/24
```

```bash
sudo ifup eth1
echo "192.168.56.120  alp" | sudo tee -a /etc/hosts
ping -c 1 alp
```

## 2. Passerelle et DNS

Depuis le poste :

```bash
ssh vagrant@192.168.56.110 hostname
vagrant snapshot save deb avant-eth0
ssh vagrant@192.168.56.110
```

Dans cette session :

```bash
sudo ifdown eth0
sudo nano /etc/network/interfaces
```

La strophe `eth0` devient :

```text
allow-hotplug eth0
iface eth0 inet static
    address 10.0.2.15/24
    gateway 10.0.2.2
```

Laissez les lignes qui suivent (`iface eth0 inet6 auto`, `pre-up sleep 2`) telles quelles.

```bash
sudo ifup eth0
echo "nameserver 10.0.2.3" | sudo tee /etc/resolv.conf
ip route
getent hosts debian.org
```

Vérifiez depuis le poste que `vagrant ssh deb` répond encore.

Si le DNS ne répond pas en 10.0.2.3, utilisez l'adresse relevée ce matin dans `/etc/resolv.conf`.

## 3. Compte

```bash
sudo adduser admin1
sudo usermod -aG sudo admin1
id admin1
```

## 4. SSH

Sur `alp` :

```bash
su - formation
ssh-keygen -t ed25519 -C "formation@alp"
ssh-copy-id admin1@deb
ssh admin1@deb hostname
```

Sur `deb`, une fois la clé testée :

```bash
sudo tee /etc/ssh/sshd_config.d/10-durcissement.conf <<'EOF'
PasswordAuthentication no
KbdInteractiveAuthentication no
PermitRootLogin no
EOF
sudo sshd -t
sudo systemctl reload ssh
```

Sur `alp`, de nouveau :

```bash
ssh admin1@deb hostname
ssh -o PubkeyAuthentication=no admin1@deb      # Permission denied (publickey).
```

L'accès de secours `ssh vagrant@192.168.56.110` par mot de passe est désormais fermé lui aussi. `vagrant ssh deb` continue de fonctionner, par clé.

## 5. Service web

```bash
sudo apt update
sudo apt install nginx
systemctl is-enabled nginx
echo "<h1>Serveur de Prénom</h1>" | sudo tee /var/www/html/index.html
```

`index.html` passe avant la page livrée, `index.nginx-debian.html`. Si les accents s'affichent mal, ajoutez `<meta charset="utf-8">` en début de page.

Sur `alp` : `wget -qO- http://deb`

## 6. Persistance

```bash
vagrant reload deb
vagrant ssh deb
ip -br addr
ip route
cat /etc/resolv.conf
getent hosts debian.org
systemctl is-active nginx ssh
```

## Pannes possibles

| Symptôme | Révélée par | Cause | Correctif |
| --- | --- | --- | --- |
| Connexion refusée sur le port 80, `restart` échoue | `sudo nginx -t`, `sudo journalctl -u nginx` | Ligne parasite en fin de `nginx.conf` | La retirer, `nginx -t`, `restart` |
| Connexion refusée sur le port 80 | `systemctl status nginx`, `sudo ss -tlnp` | nginx arrêté et désactivé | `sudo systemctl enable --now nginx` |
| Erreur 403 | `sudo tail /var/log/nginx/error.log`, `ls -l /var/www/html` | Pages illisibles pour `www-data` | `sudo chmod 644 /var/www/html/*` |
| `alp` et le poste ne joignent plus `deb` | `ip -br addr`, `ip route get 192.168.56.120` | Masque /32 sur `eth1` | `sudo ip addr flush dev eth1`, puis reposer l'adresse en /24 |
| Les noms ne sont plus résolus, les adresses répondent | `cat /etc/resolv.conf`, `dig debian.org` | Mauvais serveur DNS | Remettre `nameserver 10.0.2.3` |
| Internet injoignable, `alp` joignable | `ip route` | Route par défaut supprimée | `sudo ip route add default via 10.0.2.2` |

Réparer nginx avec `start` seul ne suffit pas pour la deuxième panne : le service resterait désactivé et la panne reviendrait au prochain démarrage.

## Exemple de compte rendu

```text
Symptôme   : http://deb répond 403 depuis alp ; ping et port 80 vont bien.
Hypothèses : réseau et service hors de cause ; configuration ou droits des fichiers.
Commandes  : curl -I http://deb ; tail error.log ; ls -l /var/www/html
Cause      : index.html en 600 root:root, illisible pour www-data.
Correctif  : chmod 644 sur les pages, vérifié par un curl en 200.
```
