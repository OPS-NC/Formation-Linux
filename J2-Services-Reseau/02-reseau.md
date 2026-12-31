# J2 · 2. Configuration réseau

**Durée :** 1 h 30 · **VM :** `deb`, `alp`

**Objectif :** configurer à la main une adresse, une route et un DNS, de façon temporaire puis persistante.

## IPv4 en bref

`192.168.56.110/24` : les 24 premiers bits désignent le réseau, les 8 derniers la machine.

| CIDR | Masque | Adresses | Utilisables |
| --- | --- | --- | --- |
| /24 | 255.255.255.0 | 256 | 254 |
| /26 | 255.255.255.192 | 64 | 62 |
| /30 | 255.255.255.252 | 4 | 2 |
| /32 | 255.255.255.255 | 1 | La machine seule |

La première adresse désigne le réseau, la dernière la diffusion. Plages privées : `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`.

Si la destination est dans le même réseau, la machine lui parle directement. Sinon, elle passe par la passerelle. Le DNS traduit les noms en adresses. Sans lui, le réseau fonctionne, mais par adresses seulement.

### Exercice sur papier

1. `192.168.56.110/24` : adresse de réseau ? de diffusion ?
2. `10.0.2.15/24` et `10.0.3.15/24` sont-elles dans le même réseau ?
3. `192.168.1.70/26` : adresse de réseau, de diffusion, plage utilisable ?
4. `172.16.5.9/30` : quelles sont les deux adresses utilisables ?
5. Combien de sous-réseaux /26 dans un /24 ?

## Lire l'existant, sur `deb`

```bash
ip -br link
ip -br addr
ip route
cat /etc/resolv.conf
cat /etc/network/interfaces
```

`eth0` est en DHCP derrière le NAT de VirtualBox. `eth1` est branchée mais éteinte (`DOWN`) et sans adresse : c'est voulu, vous allez la configurer. Retrouvez l'adresse, la passerelle et le DNS.

> Les adresses en `fe80:` et `fd17:` sont de l'IPv6, distribué lui aussi par le NAT de VirtualBox. La formation ne traite que l'IPv4, mais les deux coexistent. Si le poste a un accès IPv6, `deb` peut encore atteindre des sites par leur nom alors que sa route IPv4 est cassée.

Par où partirait un paquet vers `alp`, à cet instant ?

```bash
ip route get 192.168.56.120
```

Notez la réponse : elle va changer.

> **Curiosité du lab :** `ping 192.168.56.120` peut réussir dès maintenant, alors qu'`eth1` n'a pas d'adresse. Le paquet part vers le NAT, et votre poste, relié aux deux réseaux, le transmet. Un `ping` qui répond ne prouve donc pas que le bon chemin est pris : `ip route get` le dit.

## Configuration temporaire

```bash
sudo ip link set eth1 up
sudo ip addr add 192.168.56.110/24 dev eth1
ip -br addr show eth1
ip route get 192.168.56.120
ping -c 3 192.168.56.120
```

Quelle ligne est apparue toute seule dans `ip route` ?

Redémarrez (`sudo reboot`), reconnectez-vous et relisez `ip -br addr` : l'adresse a disparu. `ip` agit sur le noyau, pas sur des fichiers.

## Configuration persistante

Créez `/etc/network/interfaces.d/eth1` :

```text
auto eth1
iface eth1 inet static
    address 192.168.56.110/24
```

```bash
sudo ifdown --force eth1         # ifupdown oublie l'état précédent
sudo ip addr flush dev eth1      # retire une éventuelle adresse posée à la main
sudo ifup eth1
ip -br addr show eth1
```

`ifdown` peut répondre `Address not found` : sans gravité, il n'y avait rien à retirer. Juste après `ifup`, l'interface peut s'afficher `DOWN` pendant deux ou trois secondes, le temps que le lien s'établisse : relancez la dernière commande.

> **Piège :** ifupdown note dans son coin quelles interfaces il a activées, sans regarder leur état réel. Si vous retirez l'adresse avec `ip`, puis relancez `ifup eth1`, il répond `interface eth1 already configured` et ne fait rien : l'interface reste sans adresse. Le `ifdown --force` évite ce cas. Reprenez ces trois commandes à chaque modification du fichier.

Redémarrez et vérifiez que l'adresse est revenue.

`inet static` : vous fixez l'adresse. `inet dhcp` : un serveur la fournit. Un serveur a une adresse fixe ; un poste, une adresse DHCP.

Ce fichier est lu par ifupdown. Autres outils courants :

| Outil | Où |
| --- | --- |
| systemd-networkd | Serveurs, images minimales |
| NetworkManager (`nmcli`) | Postes de travail, famille Red Hat (jour 3) |
| netplan | Ubuntu, images cloud |

Un seul outil doit gérer une interface donnée.

## La passerelle

```bash
ip route
sudo ip route del default
ping -c 1 192.168.56.120
ping -c 1 1.1.1.1
sudo ip route add default via 10.0.2.2
ping -c 1 1.1.1.1
```

On teste avec une adresse IPv4, pas avec un nom : `ping debian.org` pourrait passer par l'IPv6.

Lequel des deux premiers `ping` échoue ? Pourquoi votre session `vagrant ssh` a-t-elle survécu ?

## La résolution de noms

```bash
cat /etc/resolv.conf
grep hosts /etc/nsswitch.conf    # files dns : /etc/hosts, puis le DNS
getent hosts debian.org
getent hosts alp
```

`alp` est inconnue. Ajoutez dans `/etc/hosts` de `deb` :

```text
192.168.56.120  alp
```

Et dans `/etc/hosts` de `alp` :

```text
192.168.56.110  deb
```

```bash
getent hosts alp                 # sur deb
ping -c 1 deb                    # sur alp
```

Qui écrit `/etc/resolv.conf` ? Lisez sa première ligne. Tant qu'`eth0` est en DHCP, une modification à la main peut donc être écrasée.

## Et sur `alp` ?

```bash
cat /etc/network/interfaces
```

Même format, un autre moteur. On l'applique avec `sudo rc-service networking restart`. Les lignes entre `#VAGRANT-BEGIN` et `#VAGRANT-END` ont été ajoutées par Vagrant.

---

Suite : [3. Dépannage réseau](03-depannage-reseau.md) · Corrigé : [jour 2](../corriges/jour-2.md#2-configuration-réseau)
