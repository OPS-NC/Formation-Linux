# Formateur · Pannes du TP du jour 3

À injecter sur `roc`, une par stagiaire, tirée au sort, pendant qu'il s'éloigne. Terminez par `history -c; clear`.

| N° | Panne | Commande | Symptôme à annoncer |
| --- | --- | --- | --- |
| 1 | Port fermé | `sudo firewall-cmd -q --permanent --remove-port=8085/tcp; sudo firewall-cmd -q --reload` | « `alp` ne voit plus le site » |
| 2 | Mauvaise étiquette | `sudo chcon -R -t user_home_t /srv/intranet` | « Le site affiche une erreur » |
| 3 | Port retiré de la politique | `sudo semanage port -d -t http_port_t -p tcp 8085; sudo systemctl restart nginx` | « Le site ne répond plus » |
| 4 | Script non exécutable | `sudo chmod 644 /usr/local/bin/sauvegarde.sh; sudo systemctl start sauvegarde` | « La sauvegarde ne marche plus » |
| 5 | Masque erroné | `sudo nmcli connection modify lab ipv4.addresses 192.168.56.130/32; sudo nmcli connection up lab` | « `alp` ne joint plus `roc` » |
| 6 | Timer désactivé | `sudo systemctl disable --now sauvegarde.timer` | « Pas de sauvegarde cette nuit » |

- Les six pannes résistent à un redémarrage.
- Panne 2 : refusez `setenforce 0` comme correctif, et aussi `chcon`, qui ne tient pas.
- Pour la panne 5, le symptôme se constate depuis `alp` ou le poste.
- Panne 6 : le point complet exige `enable`, pas seulement `start`.

Diagnostic et correctifs : [corrigé](../corriges/tp-jour-3.md#pannes-possibles).
