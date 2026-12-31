# J2 · 3. Pannes de l'atelier

> Réservé à celui qui injecte. Si vous êtes en train de diagnostiquer, refermez ce fichier.

Lancez la commande, effacez l'écran avec `clear`, rendez le clavier et annoncez seulement le symptôme.

| N° | Panne | VM | Commande | Symptôme à annoncer |
| --- | --- | --- | --- | --- |
| 1 | Interface désactivée | `deb` | `sudo ip link set eth1 down` | « `alp` n'arrive plus à joindre `deb` » |
| 2 | Masque en /32 | `deb` | `sudo ip addr flush dev eth1; sudo ip addr add 192.168.56.110/32 dev eth1` | « `alp` n'arrive plus à joindre `deb` » |
| 3 | Route par défaut supprimée | `deb` | `sudo pkill -STOP dhcpcd; sudo ip route del default; sudo ip -6 route del default` | « `deb` n'a plus Internet » |
| 4 | Serveur DNS erroné | `deb` | `sudo pkill -STOP dhcpcd; sudo sed -i 's/^nameserver.*/nameserver 192.0.2.53/' /etc/resolv.conf` | « `apt update` ne marche plus sur `deb` » |
| 5 | nginx arrêté | `alp` | `sudo rc-service nginx stop` | « Le site de `alp` ne répond plus » |

Pour les pannes 1 et 2, faites constater le symptôme depuis `alp` (`ping -c 3 deb`). Depuis `deb`, un `ping` vers `alp` peut continuer de répondre en passant par le NAT et par le poste, ce que montre `ip route get 192.168.56.120`.

Pour les pannes 3 et 4, `pkill -STOP dhcpcd` gèle le client DHCP. Sans cela, il réécrit `/etc/resolv.conf` et rétablit la route IPv6 au bout de deux à trois minutes, et la panne se répare toute seule. La panne 3 retire aussi la route IPv6 : sinon `apt update` continue de fonctionner par ce chemin sur les postes qui ont l'IPv6.

## Remettre en état

Après chaque panne, même si l'autre l'a réparée : pour les 3 et 4, `pkill -CONT` réveille le client DHCP.

| N° | Commande |
| --- | --- |
| 1 | `sudo ip link set eth1 up` |
| 2 | `sudo ip addr flush dev eth1; sudo ip addr add 192.168.56.110/24 dev eth1` |
| 3 | `sudo ip route add default via 10.0.2.2; sudo pkill -CONT dhcpcd` (la route IPv6 revient seule en quelques minutes) |
| 4 | `sudo sed -i 's/^nameserver.*/nameserver 10.0.2.3/' /etc/resolv.conf; sudo pkill -CONT dhcpcd` |
| 5 | `sudo rc-service nginx start` |

En dernier recours : `vagrant snapshot restore deb avant-pannes`.
