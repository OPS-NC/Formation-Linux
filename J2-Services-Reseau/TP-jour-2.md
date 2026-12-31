# TP du jour 2 · Mettre en service un serveur web et le dépanner

**Durée :** 1 h 15 · **VM :** `deb`, `alp`

`deb` devient le serveur web de l'équipe. Vous repartez d'une machine propre, vous la configurez seul, puis vous diagnostiquez une panne.

| Temps | Phase |
| --- | --- |
| 5 min | Consignes et restauration du snapshot |
| 45 min | Mise en service |
| 20 min | Panne et compte rendu |
| 5 min | Correction collective |

## Point de départ

```bash
vagrant snapshot restore deb j2-depart
```

`deb` revient à l'état de ce matin : plus d'adresse sur `eth1`, plus de clé SSH, plus de ligne `alp` dans `/etc/hosts`. `alp` n'est pas restaurée : son compte `formation`, son `/etc/hosts` et son durcissement SSH restent en place.

## Mise en service

### 1. Réseau local

- `eth1` en `192.168.56.110/24`, de façon persistante.
- `alp` nommée dans `/etc/hosts`.

### 2. Passerelle et DNS

`eth0` porte la connexion de Vagrant : une erreur ici coupe `vagrant ssh`. Préparez donc le retour **avant** :

1. Depuis le poste, vérifiez l'accès de secours : `ssh vagrant@192.168.56.110`. Si SSH signale une empreinte différente, supprimez l'ancienne avec `ssh-keygen -R 192.168.56.110`.
2. `vagrant snapshot save deb avant-eth0`
3. Faites la suite **depuis l'accès de secours**, pas depuis `vagrant ssh`.

Passez `eth0` de DHCP en statique :

| Réglage | Valeur |
| --- | --- |
| Adresse | `10.0.2.15/24` |
| Passerelle | `10.0.2.2` |
| DNS | `10.0.2.3`, dans `/etc/resolv.conf` |

Arrêtez l'interface **avant** de modifier son fichier, pour que le client DHCP s'arrête aussi :

```bash
sudo ifdown eth0
# ... modifier /etc/network/interfaces ...
sudo ifup eth0
# ... puis écrire /etc/resolv.conf ...
```

### 3. Compte

Créez `admin1`, membre du groupe `sudo`.

### 4. SSH

- Depuis `alp`, avec le compte `formation`, connectez-vous à `admin1@deb` par clé.
- Une fois la clé testée, désactivez l'authentification par mot de passe sur `deb`.

### 5. Service web

- Installez nginx et vérifiez qu'il est activé au démarrage.
- Remplacez la page d'accueil par une page portant votre nom. La racine du site est `/var/www/html`.

### 6. Persistance

`vagrant reload deb`, puis vérifiez **tout** à nouveau avec la grille.

## Panne

Annoncez que vous êtes prêt et éloignez-vous du poste. Le formateur injecte une panne sur `deb`.

Rendez un compte rendu de cinq lignes :

```text
Symptôme   :
Hypothèses :
Commandes  :
Cause      :
Correctif  :
```

## Grille de validation

| Critère | Vérification | Points |
| --- | --- | --- |
| Adresse `eth1` persistante | Après redémarrage : `ip -br addr show eth1`, `ping -c 1 alp` | /3 |
| Passerelle et DNS en statique | `grep -r eth0 /etc/network/interfaces*` montre `inet static`, `ip route` montre `default via 10.0.2.2`, `getent hosts debian.org` répond | /3 |
| Compte d'administration | `id admin1` montre le groupe `sudo`, `sudo -l -U admin1` | /2 |
| Connexion par clé | Depuis `alp` : `ssh admin1@deb hostname` sans le mot de passe d'`admin1` | /3 |
| Mot de passe SSH désactivé | Depuis `alp` : `ssh -o PubkeyAuthentication=no admin1@deb` est refusé | /2 |
| Service web actif et persistant | `systemctl is-enabled nginx`, `wget -qO- http://deb` depuis `alp`, `http://192.168.56.110` dans le navigateur du poste | /3 |
| Diagnostic de la panne | Cause identifiée et service rétabli | /2 |
| Compte rendu | Démarche lisible, commandes justifiées | /2 |
| **Total** | | **/20** |

---

Corrigé : [TP du jour 2](../corriges/tp-jour-2.md) · Demain : [Jour 3](../J3-Rocky/01-rocky-dnf.md)
