# TP du jour 3 · Un intranet sur Rocky, sauvegardé chaque nuit

**Durée :** 1 h 15 · **VM :** `roc`, `alp`

L'équipe veut un petit site interne sur `roc`. Il écoute sur un port à part, vit dans son propre répertoire et doit être sauvegardé. SELinux et le pare-feu restent actifs.

| Temps | Phase |
| --- | --- |
| 5 min | Consignes et restauration du snapshot |
| 45 min | Mise en service |
| 20 min | Panne et compte rendu |
| 5 min | Correction collective |

## Point de départ

```bash
vagrant snapshot restore roc j3-depart
```

`roc` revient à l'état de ce matin : ni connexion `lab`, ni nginx, ni script, ni réglage SELinux ou firewalld.

## Mise en service

1. **Réseau.** `enp0s8` en `192.168.56.130/24`, de façon persistante. `alp` nommée dans `/etc/hosts`.
2. **Site.** nginx sert `/srv/intranet` sur le port `8085`. La page d'accueil porte votre nom. Le service est actif au démarrage.
3. **SELinux.** Le mode reste `Enforcing`. L'étiquette du répertoire est déclarée dans la politique : elle doit résister à un `restorecon`.
4. **Pare-feu.** Le port `8085/tcp` est ouvert, de façon permanente. Le port 80 reste fermé.
5. **Sauvegarde.** Un script archive `/srv/intranet` dans `/var/backups/lab` et garde les cinq dernières archives. Il rend un code différent de 0 si le répertoire n'existe pas. Un timer systemd le lance chaque nuit à 2 h 30.
6. **Persistance.** `vagrant reload roc`, puis vérifiez **tout** à nouveau avec la grille.

Vous avez le droit de reprendre le script de la séquence 5. Relisez-le ligne à ligne : vous devez pouvoir expliquer chacune.

## Panne

Annoncez que vous êtes prêt et éloignez-vous du poste. Le formateur injecte une panne sur `roc`.

Rendez un compte rendu de cinq lignes : symptôme, hypothèses, commandes, cause, correctif.

## Grille de validation

| Critère | Vérification, après redémarrage | Points |
| --- | --- | --- |
| Adresse persistante | `nmcli connection show --active` montre `lab`, `ping -c 1 alp` | /2 |
| Site actif | `systemctl is-enabled nginx`, `curl http://localhost:8085` | /3 |
| SELinux respecté | `getenforce` répond `Enforcing`, `sudo restorecon -Rv /srv/intranet` n'affiche rien, `sudo semanage fcontext -l -C` montre la règle | /3 |
| Pare-feu minimal | Depuis `alp` : `curl http://192.168.56.130:8085` répond, `nc -zv 192.168.56.130 80` échoue | /3 |
| Script | Archive lisible avec `tar -tzf`, code d'erreur sur un répertoire absent | /3 |
| Timer | `systemctl list-timers` annonce 2 h 30, `sudo systemctl start` sur le service produit une archive | /2 |
| Diagnostic de la panne | Cause identifiée et service rétabli | /2 |
| Compte rendu | Démarche lisible, commandes justifiées | /2 |
| **Total** | | **/20** |

---

Corrigé : [TP du jour 3](../corriges/tp-jour-3.md) · Demain : [Jour 4](../J4-Docker/01-conteneurs-vm.md)
