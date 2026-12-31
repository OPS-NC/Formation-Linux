# J2 · 3. Dépannage réseau

**Durée :** 1 h 30 · **VM :** `deb`, `alp`

**Objectif :** diagnostiquer une panne avec méthode, de la couche basse vers la couche haute, sans modifier au hasard.

## La méthode en neuf questions

On ne passe à la suivante que si la précédente est validée.

| N° | Question | Commande |
| --- | --- | --- |
| 1 | L'interface est-elle active ? | `ip -br link` |
| 2 | A-t-elle la bonne adresse et le bon masque ? | `ip -br addr` |
| 3 | Le voisin répond-il ? | `ping -c 3 192.168.56.120`, `ip neigh` |
| 4 | Quelle route sera prise ? | `ip route get 192.168.56.120`, `ip route get 1.1.1.1` |
| 5 | Où le chemin s'arrête-t-il ? | `traceroute`, `mtr` |
| 6 | Le nom est-il résolu, et par qui ? | `getent hosts alp`, `dig debian.org` |
| 7 | Le service écoute-t-il ? | `sudo ss -tlnp` sur `deb`, `rc-status` sur `alp` |
| 8 | Le port est-il joignable ? | `nc -zv alp 80`, `curl -I http://alp` |
| 9 | Que voit-on passer sur le fil ? | `sudo tcpdump -ni eth1 icmp` |

`getent` suit le même chemin que les applications (`/etc/hosts`, puis DNS). `dig` interroge seulement le DNS : `dig alp` échoue même quand `ping alp` fonctionne. Pour isoler le DNS, testez par adresse, puis par nom.

## Prendre les outils en main (25 min)

```bash
sudo apt install bind9-dnsutils traceroute mtr-tiny tcpdump netcat-openbsd curl
```

Déroulez les neuf questions sur le lab sain et gardez les sorties sous la main :

```bash
ip -br link
ip -br addr
ping -c 3 192.168.56.120
ip neigh
ip route get 192.168.56.120
ip route get 1.1.1.1
traceroute -n 1.1.1.1
getent hosts alp
dig debian.org
sudo ss -tlnp
nc -zv alp 80
curl -I http://alp
```

Pour `tcpdump`, ouvrez deux sessions sur `deb` : la capture dans l'une, un `ping` vers `alp` dans l'autre. Distinguez `echo request` et `echo reply`.

« Ça ne marche pas » ne suffit pas comme symptôme, relevez le message d'erreur exact :

| Message | Sens |
| --- | --- |
| `Connection refused` | La machine répond, rien n'écoute sur ce port |
| `Connection timed out` | Pas de réponse : machine éteinte, filtrage ou mauvais chemin |
| `Network is unreachable` | Aucune route pour cette destination |
| `Temporary failure in name resolution` | Le DNS ne répond pas |
| `404 Not Found` | Réseau et service vont bien, la page n'existe pas |

## Atelier : cinq pannes en binômes (40 min)

À tour de rôle, l'un injecte une panne sur les VM de l'autre, sans la nommer. L'autre remplit une [fiche de diagnostic](../fiches/diagnostic-reseau.md) par panne.

Le tableau des pannes est dans [un fichier à part](03-pannes-atelier.md). Ne l'ouvrez que lorsque c'est votre tour d'injecter.

Avant de commencer :

```bash
vagrant snapshot save deb avant-pannes
vagrant snapshot save alp avant-pannes
```

Trois règles :

1. Observer avant de modifier.
2. Une seule modification à la fois.
3. Vérifier le retour à la normale, et pas seulement la disparition du symptôme.

## Mise en commun (10 min)

Construisez un arbre de décision collectif. Première question proposée : « Est-ce que ça marche par adresse IP ? »

---

Suite : [4. SSH](04-ssh.md) · Corrigé : [jour 2](../corriges/jour-2.md#3-dépannage-réseau)
