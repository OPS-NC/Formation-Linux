# Formateur · Pannes du TP du jour 2

À injecter sur `deb`, une par stagiaire, tirée au sort, pendant qu'il s'éloigne. Terminez par `history -c; clear`.

| N° | Panne | Commande | Symptôme à annoncer |
| --- | --- | --- | --- |
| 1 | Erreur de syntaxe nginx | `sudo sh -c 'echo oups >> /etc/nginx/nginx.conf'; sudo systemctl restart nginx` | « Le site ne répond plus » |
| 2 | nginx arrêté et désactivé | `sudo systemctl disable --now nginx` | « Le site ne répond plus » |
| 3 | Page illisible | `sudo sh -c 'chmod 600 /var/www/html/*'` | « Le site affiche une erreur » |
| 4 | Masque erroné sur `eth1` | `sudo ip addr flush dev eth1; sudo ip addr add 192.168.56.110/32 dev eth1` | « `alp` ne joint plus `deb` » |
| 5 | `resolv.conf` modifié | `sudo sed -i 's/^nameserver.*/nameserver 192.0.2.53/' /etc/resolv.conf` | « `apt update` ne marche plus » |
| 6 | Route par défaut supprimée | `sudo sysctl -qw net.ipv6.conf.eth0.disable_ipv6=1; sudo ip route del default` | « `deb` n'a plus Internet » |

- Les pannes 4 et 6 disparaissent au redémarrage. Si le stagiaire redémarre, demandez-lui quand même la cause.
- Pour la panne 4, le symptôme se constate depuis `alp` ou le poste. Depuis `deb`, `ping alp` peut répondre en passant par le NAT.
- Panne 5 : elle tient dans la durée, parce que le TP a remplacé le client DHCP par une configuration statique. Si le stagiaire a laissé `eth0` en DHCP, faites précéder la commande de `sudo pkill -STOP dhcpcd;`, sinon le client répare le fichier en deux à trois minutes.
- Panne 6 : l'IPv6 est coupé en même temps, sinon `apt update` continue de fonctionner par ce chemin sur les postes qui ont l'IPv6. Remettre la route IPv4 suffit à réparer ; l'IPv6 revient au redémarrage.
- Panne 2 : le point complet exige `enable`, pas seulement `start`.

Diagnostic et correctifs : [corrigé](../corriges/tp-jour-2.md#pannes-possibles).
