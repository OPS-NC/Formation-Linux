# J3 · 4. SELinux

**Durée :** 1 h 15 · **VM :** `roc`

**Objectif :** reconnaître un blocage SELinux, le corriger, et ne jamais désactiver SELinux pour s'en débarrasser.

## À quoi sert SELinux ?

Les permissions du jour 1 dépendent du propriétaire du fichier : il peut tout ouvrir, et root passe partout. Si un attaquant prend le contrôle de nginx, il hérite de tout ce que le compte de nginx peut lire.

SELinux ajoute un second contrôle, tenu par le noyau. Chaque processus et chaque fichier porte une étiquette, et une politique livrée avec la distribution dit quel type de processus accède à quel type de fichier. Ce qui n'est pas prévu est refusé, même à root.

```text
demande d'accès --> permissions rwx --> SELinux --> accès
                       | refus             | refus
                       v                   v
                   Permission denied   Permission denied, et une trace « AVC »
```

Les deux refus donnent le même message. C'est ce qui rend SELinux déroutant : `ls -l` ne montre rien d'anormal.

Debian fait un choix proche avec AppArmor, qui raisonne sur des chemins et non sur des étiquettes.

## Lire les étiquettes (10 min)

```bash
getenforce
sestatus
ls -Z /etc/passwd ~/.bashrc
ls -dZ /usr/share/nginx/html /srv
ps -eZ | grep nginx
```

L'option `-Z` existe sur `ls`, `ps`, `id` et d'autres. Une étiquette a quatre champs, seul le troisième nous intéresse, le type :

```text
system_u:object_r:httpd_sys_content_t:s0
                  \_________________/
                         type
```

nginx tourne avec le type `httpd_t`. La politique l'autorise à lire les fichiers `httpd_sys_content_t`, pas ceux d'un répertoire personnel.

| Mode | Effet |
| --- | --- |
| `Enforcing` | Refuse et note |
| `Permissive` | Note, sans refuser. Utile pour un diagnostic |
| `Disabled` | Inactif. Les fichiers créés n'ont plus d'étiquette |

## TP : un site qui refuse de s'afficher (45 min)

Vous publiez un site hors du répertoire habituel et sur un port inhabituel. Suivez les étapes dans l'ordre, les pannes sont voulues.

### 1. Mettre le site en place

Préparez la page dans votre répertoire personnel, puis déplacez-la :

```bash
echo "<h1>Site de roc</h1>" > ~/index.html
sudo mkdir -p /srv/site
sudo mv ~/index.html /srv/site/
```

Créez `/etc/nginx/conf.d/site.conf` :

```text
server {
    listen 8085;
    root /srv/site;
}
```

```bash
sudo nginx -t
sudo systemctl restart nginx
```

`nginx -t` valide la configuration, et pourtant le service ne démarre pas.

### 2. Première panne : le port

```bash
sudo journalctl -u nginx -n 10
```

Trouvez la ligne `Permission denied`. Le processus principal de nginx est lancé par root, et le port est supérieur à 1024 : les permissions classiques n'expliquent rien. Cherchez la trace de SELinux :

```bash
sudo ausearch -m avc -ts recent
```

Lisez une ligne `denied` :

| Fragment | Sens |
| --- | --- |
| `{ name_bind }` | L'action refusée : prendre un port |
| `comm="nginx"` | Le programme |
| `src=8085` | Le port demandé |
| `scontext=...:httpd_t:...` | L'étiquette du processus |
| `tcontext=...:unreserved_port_t:...` | L'étiquette de la cible |

Les ports ont donc eux aussi un type. Listez ceux que `httpd_t` peut utiliser, et ajoutez le vôtre :

```bash
sudo semanage port -l | grep -w http_port_t
sudo semanage port -a -t http_port_t -p tcp 8085
sudo systemctl restart nginx
systemctl is-active nginx
```

### 3. Deuxième panne : le fichier

```bash
curl -I http://localhost:8085
sudo tail -n 3 /var/log/nginx/error.log
ls -l /srv/site/index.html
```

Erreur 403, alors que le fichier est lisible par tous. Comparez les étiquettes :

```bash
ls -Z /srv/site/index.html /usr/share/nginx/html/nginx-logo.png
```

`mv` a conservé l'étiquette d'origine, celle d'un répertoire personnel. `restorecon` remet l'étiquette prévue par la politique pour cet emplacement :

```bash
sudo restorecon -Rv /srv/site
curl -I http://localhost:8085
```

Toujours 403. Lisez ce que `restorecon` a affiché : l'étiquette a changé, mais la politique ne sait pas que `/srv/site` est un site web. Il faut le lui dire, puis réappliquer :

```bash
sudo semanage fcontext -a -t httpd_sys_content_t '/srv/site(/.*)?'
sudo restorecon -Rv /srv/site
curl http://localhost:8085
```

`(/.*)?` est une expression régulière : le répertoire lui-même et tout ce qu'il contient.

### 4. Vérifier que SELinux était bien la cause

En cas de doute, passez quelques secondes en mode permissif :

```bash
sudo setenforce 0
curl -I http://localhost:8085
sudo setenforce 1
getenforce
```

Si la panne disparaît en permissif et revient ensuite, SELinux est en cause. Ce test sert au diagnostic. On remet toujours `Enforcing` après.

### 5. Relire ses réglages

```bash
sudo semanage port -l -C
sudo semanage fcontext -l -C
```

`-C` n'affiche que les réglages locaux : c'est la liste à reporter sur un nouveau serveur. Les lignes `VBox` viennent de la box.

## Les booléens (10 min)

Certains choix courants sont prévus dans la politique, sous forme d'interrupteurs :

```bash
getsebool -a | grep httpd | less
getsebool httpd_can_network_connect
sudo setsebool -P httpd_can_network_connect on
```

Celui-ci autorise un serveur web à ouvrir des connexions vers d'autres machines, par exemple pour transmettre les demandes à une application. `-P` rend le réglage permanent. Remettez-le à `off` : on n'ouvre que ce qui sert.

## Méthode

1. Le message est `Permission denied`, ou 403, et `ls -l` semble correct.
2. `sudo ausearch -m avc -ts recent` : y a-t-il un refus à cette heure-là ?
3. Le corriger dans cet ordre : l'étiquette du fichier (`restorecon`, `semanage fcontext`), le port (`semanage port`), un booléen (`setsebool -P`).

> **Pièges.** `chcon` change une étiquette sans l'enregistrer dans la politique : le prochain `restorecon` l'efface. Et le conseil « désactivez SELinux », fréquent sur les forums, supprime la protection de toute la machine pour un seul fichier mal étiqueté.

---

Suite : [5. Scripts et tâches planifiées](05-scripts-planification.md) · Corrigé : [jour 3](../corriges/jour-3.md#4-selinux)
