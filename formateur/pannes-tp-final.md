# Formateur · Pannes du TP final

À injecter sur le poste du stagiaire, dans `J4-Docker/carnet/`, pendant qu'il s'éloigne. Terminez par `history -c; clear`.

| N° | Panne | Commande | Symptôme à annoncer |
| --- | --- | --- | --- |
| 1 | Base arrêtée | `docker compose stop db` | « Le carnet ne marche plus » |
| 2 | Mauvais port | `sed -i 's/:8000"/:8001"/' compose.yaml; docker compose up -d` | « Le site ne répond plus » |
| 3 | Mot de passe changé | `sed -i 's/^DB_PASSWORD=.*/DB_PASSWORD=nouveau/' .env; docker compose up -d` | « J'ai changé le mot de passe, plus rien ne marche » |
| 4 | Volume mal monté | `sed -i 's#donnees:/var/lib/postgresql.*#donnees:/var/lib/postgres#' compose.yaml; docker compose down; docker compose up -d` | « Toutes les notes ont disparu » |
| 5 | Mauvais hôte | `sed -i 's/DB_HOST: .*/DB_HOST: localhost/' compose.yaml; docker compose up -d` | « Le site ne répond plus » |

- Avant la panne 3, notez le mot de passe du stagiaire : il doit le retrouver, ou vous le demander.
- Panne 4 : le `down` est indispensable. Avec `up -d` seul, Compose reprend l'ancien montage en recréant le conteneur, et rien ne se voit.
- Panne 4 : les notes sont intactes dans le volume. Surveillez le stagiaire, un `docker compose down -v` les détruirait. Vérifiez avant l'injection que `sauvegarde.sql` existe.
- Les commandes supposent un `compose.yaml` proche du corrigé. Relisez celui du stagiaire avant d'injecter.

Diagnostic et correctifs : [corrigé](../corriges/tp-final.md#pannes-possibles).
