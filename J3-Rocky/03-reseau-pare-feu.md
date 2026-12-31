# J3 · 3. Réseau et pare-feu

**Durée :** 1 h 15 · **VM :** `roc`, `alp`

**Objectif :** configurer une interface avec NetworkManager et n'ouvrir que les ports nécessaires avec firewalld.

## NetworkManager

Hier, sur `deb`, vous écriviez un fichier que lisait `ifup`. Sur `roc`, NetworkManager est un service qui tourne en permanence, et `nmcli` lui donne des ordres.

Il distingue deux objets :

- le périphérique (`device`) est la carte : `enp0s8` ;
- la connexion (`connection`) est un jeu de réglages enregistré, que l'on applique à une carte.

```bash
nmcli device
nmcli connection
ip -br addr
```

`enp0s8` est `disconnected` : la carte est branchée, mais aucune connexion ne lui est associée. C'est la situation d'`eth1` hier sur `deb`.

### Créer la connexion (15 min)

```bash
sudo nmcli connection add type ethernet ifname enp0s8 con-name lab \
     ipv4.method manual ipv4.addresses 192.168.56.130/24
nmcli connection
ip -br addr show enp0s8
ping -c 3 192.168.56.120
```

Le `\` en fin de ligne prolonge la commande sur la ligne suivante.

La connexion est active tout de suite et persistante. NetworkManager a écrit un fichier :

```bash
sudo cat /etc/NetworkManager/system-connections/lab.nmconnection
```

Modifier se fait en deux temps : on change les réglages enregistrés, puis on réactive la connexion.

```bash
sudo nmcli connection modify lab ipv4.addresses 192.168.56.131/24
ip -br addr show enp0s8          # rien n'a changé
sudo nmcli connection up lab
ip -br addr show enp0s8
```

Remettez `192.168.56.130/24`, puis ajoutez `192.168.56.120  alp` dans `/etc/hosts` de `roc`, et `192.168.56.130  roc` dans celui de `alp`.

| Geste | `deb`, ifupdown | `roc`, NetworkManager |
| --- | --- | --- |
| Voir l'état | `ip -br addr` | `nmcli device`, `ip -br addr` |
| Configurer | `/etc/network/interfaces.d/eth1` | `nmcli connection add`, `modify` |
| Appliquer | `ifup eth1` | `nmcli connection up lab` |
| Arrêter | `ifdown eth1` | `nmcli connection down lab` |
| DNS | `/etc/resolv.conf` | `nmcli connection modify lab ipv4.dns 192.0.2.1` |

> `enp0s3` est le lien de Vagrant : on ne modifie pas sa connexion.

## Le pare-feu (45 min)

nginx tourne sur `roc` depuis ce matin. Sinon : `sudo dnf install nginx`, puis `sudo systemctl enable --now nginx`.

```bash
curl -I http://localhost         # sur roc
curl -I http://192.168.56.130    # sur alp
```

La première commande répond, la seconde échoue. Avec la méthode d'hier, vérifiez les couches une à une : `alp` joint-elle `roc` ? nginx écoute-t-il, et sur quelle adresse ? Que dit `nc -zv 192.168.56.130 80` depuis `alp` ?

Le voisin répond, le service écoute, mais le port est injoignable : un pare-feu est sur le chemin. Rocky en active un dès l'installation, Debian non.

```bash
sudo firewall-cmd --state
sudo firewall-cmd --get-active-zones
sudo firewall-cmd --list-all
```

Une zone est un niveau de confiance associé à des interfaces. Ici, tout est dans `public`, qui n'accepte que les services de la ligne `services:`.

### Ouvrir le port HTTP

```bash
sudo firewall-cmd --add-service=http
```

Vérifiez depuis `alp`. Puis rechargez le pare-feu, comme le ferait un redémarrage :

```bash
sudo firewall-cmd --reload
sudo firewall-cmd --list-services
```

`http` a disparu. firewalld garde deux configurations : celle en mémoire, qui s'applique tout de suite, et celle sur disque, qui sera relue. Pour écrire sur le disque :

```bash
sudo firewall-cmd --permanent --add-service=http
sudo firewall-cmd --reload
sudo firewall-cmd --list-services
```

Vous connaissez déjà cette distinction : `ip addr add` face au fichier de configuration, `systemctl start` face à `enable`, `mount` face à `fstab`.

### Services et ports

Un service firewalld est un nom posé sur des ports : `firewall-cmd --info-service=http`. Quand aucun nom n'existe, on ouvre le port :

```bash
sudo firewall-cmd --permanent --add-port=8085/tcp
sudo firewall-cmd --permanent --remove-port=8085/tcp
```

### Exercice (15 min)

1. Le service `cockpit` (administration par le web) est autorisé. Sur quel port ? Quelqu'un écoute-t-il dessus ? Personne ne s'en sert ici : fermez-le dans le pare-feu, puis arrêtez et désactivez l'unité `cockpit.socket`.
2. N'acceptez HTTP que depuis `alp`. Retirez d'abord le service `http`, puis ajoutez une règle riche :

   ```bash
   sudo firewall-cmd --permanent --add-rich-rule='rule family="ipv4" source address="192.168.56.120" service name="http" accept'
   ```

   Testez depuis `alp`, puis depuis votre poste. Revenez ensuite à l'ouverture simple.
3. Que se passerait-il si vous retiriez le service `ssh` ? Votre session en cours serait-elle coupée ? Réfléchissez, n'essayez pas.

> **Trois messages à savoir distinguer.** `Connection refused` : la machine répond, rien n'écoute. `Host is unreachable` alors que le `ping` passe : firewalld rejette la demande. `Connection timed out` : la demande est jetée sans réponse.

---

Suite : [4. SELinux](04-selinux.md) · Corrigé : [jour 3](../corriges/jour-3.md#3-réseau-et-pare-feu)
