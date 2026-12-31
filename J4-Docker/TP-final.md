# TP final · Mettre une application en conteneurs

**Durée :** 1 h 30 · **Machine :** votre poste

L'équipe a écrit un carnet de bord : une application web Python qui enregistre des notes dans PostgreSQL. Elle vous donne le code, rien d'autre. À vous de la rendre exploitable.

| Temps | Phase |
| --- | --- |
| 5 min | Consignes et lecture du code |
| 50 min | Mise en service |
| 20 min | Panne et compte rendu |
| 15 min | Correction collective et bilan des quatre jours |

## Ce que vous recevez

Le répertoire [`carnet/`](carnet/) contient `app.py`, `requirements.txt` et `templates/index.html`. Lisez `app.py` et relevez :

- les quatre variables d'environnement attendues ;
- ce qui se passe au démarrage si la base ne répond pas ;
- l'adresse `/sante`, qui répond `ok` quand l'application et sa base fonctionnent.

L'application se lance comme celle de ce matin : `gunicorn --bind 0.0.0.0:8000 app:app`.

## Travail demandé

### 1. L'image

Écrivez le `Dockerfile` et le `.dockerignore` : version de Python précisée, dépendances installées avant la copie du code, exécution par un compte sans privilège. N'oubliez pas le répertoire `templates`.

### 2. La pile

Écrivez `compose.yaml` avec deux services, `web` et `db`.

- `web` est publié sur `127.0.0.1:8080`.
- `db` utilise `postgres:18-alpine`. Elle n'est **pas** publiée sur le poste.
- La base et le compte s'appellent `carnet`. L'image PostgreSQL les crée au premier démarrage à partir de `POSTGRES_DB`, `POSTGRES_USER` et `POSTGRES_PASSWORD`.
- Le mot de passe vient d'un fichier `.env`.
- Les données sont dans un volume nommé `donnees`, monté sur `/var/lib/postgresql`.
- Les deux services redémarrent seuls.

### 3. L'ordre de démarrage

PostgreSQL met quelques secondes à accepter des connexions. Ajoutez à `db` un contrôle de santé, et faites attendre `web` :

```yaml
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U carnet"]
      interval: 5s
      retries: 10
```

```yaml
    depends_on:
      db:
        condition: service_healthy
```

### 4. La preuve

1. Ajoutez deux notes dans le navigateur, sur `http://localhost:8080`.
2. `docker compose down`, puis `docker compose up -d` : les notes sont toujours là.
3. Sauvegardez la base dans un fichier, et vérifiez que vos notes y figurent :

   ```bash
   docker compose exec -T db pg_dump -U carnet carnet > sauvegarde.sql
   grep -A 3 '^COPY' sauvegarde.sql
   ```

## Panne

Annoncez que vous êtes prêt et éloignez-vous du poste. Le formateur injecte une panne.

Rendez un compte rendu de cinq lignes : symptôme, hypothèses, commandes, cause, correctif.

## Grille de validation

| Critère | Vérification | Points |
| --- | --- | --- |
| Image construite proprement | Étape `pip install` en `CACHED` après une modification d'`app.py` | /3 |
| Compte sans privilège | `docker compose exec web id` ne montre pas `uid=0` | /2 |
| Application en service | `curl http://localhost:8080/sante` répond `ok`, `docker compose ps` montre `db` en `healthy` | /3 |
| Base isolée | Aucun port publié pour `db` dans `docker compose ps` | /2 |
| Données persistantes | Notes présentes après `down` puis `up -d` | /3 |
| Secret hors du fichier | Pas de mot de passe dans `compose.yaml`, `.env` en mode `600` | /1 |
| Sauvegarde | `sauvegarde.sql` contient les notes | /2 |
| Diagnostic de la panne | Cause identifiée et service rétabli | /2 |
| Compte rendu | Démarche lisible, commandes justifiées | /2 |
| **Total** | | **/20** |

## Bilan

Vous avez mis en service un site de trois façons : sur Debian le jour 2, sur Rocky le jour 3, en conteneurs aujourd'hui. Pour chacune, où sont les fichiers du site, qui relance le service, où lit-on les journaux, comment ouvre-t-on un port ? Que faudrait-il pour reproduire l'installation sur une deuxième machine ?

## Nettoyer le poste

```bash
docker compose down -v           # supprime aussi les notes
docker image prune
```

---

Corrigé : [TP final](../corriges/tp-final.md)
