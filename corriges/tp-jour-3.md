# Corrigé · TP du jour 3

[Énoncé](../J3-Rocky/TP-jour-3.md)

## 1. Réseau

```bash
sudo nmcli connection add type ethernet ifname enp0s8 con-name lab \
     ipv4.method manual ipv4.addresses 192.168.56.130/24
echo "192.168.56.120  alp" | sudo tee -a /etc/hosts
ping -c 1 alp
```

## 2 et 3. Site et SELinux

En déclarant port et étiquette **avant** de démarrer nginx, on ne rencontre aucune panne :

```bash
sudo dnf install nginx
sudo mkdir -p /srv/intranet
echo "<h1>Intranet de Prénom</h1>" | sudo tee /srv/intranet/index.html
sudo tee /etc/nginx/conf.d/intranet.conf <<'EOF'
server {
    listen 8085;
    root /srv/intranet;
}
EOF

sudo semanage port -a -t http_port_t -p tcp 8085
sudo semanage fcontext -a -t httpd_sys_content_t '/srv/intranet(/.*)?'
sudo restorecon -Rv /srv/intranet

sudo nginx -t
sudo systemctl enable --now nginx
curl http://localhost:8085
```

## 4. Pare-feu

```bash
sudo firewall-cmd --permanent --add-port=8085/tcp
sudo firewall-cmd --reload
sudo firewall-cmd --list-all
```

nginx écoute aussi sur le port 80, à cause du bloc `server` livré dans `nginx.conf`. Le pare-feu le masque de l'extérieur. Retirer ce bloc serait encore mieux.

## 5. Sauvegarde

Le script est celui de la [séquence 5](../J3-Rocky/05-scripts-planification.md#le-script-de-sauvegarde-20-min), enregistré dans `/usr/local/bin/sauvegarde.sh` en `755`.

```bash
sudo tee /etc/systemd/system/sauvegarde.service <<'EOF'
[Unit]
Description=Sauvegarde de l'intranet

[Service]
Type=oneshot
ExecStart=/usr/local/bin/sauvegarde.sh /srv/intranet
EOF

sudo tee /etc/systemd/system/sauvegarde.timer <<'EOF'
[Unit]
Description=Sauvegarde de l'intranet toutes les nuits

[Timer]
OnCalendar=*-*-* 02:30:00
Persistent=true

[Install]
WantedBy=timers.target
EOF

sudo systemctl daemon-reload
sudo systemctl start sauvegarde.service
sudo journalctl -u sauvegarde -n 5
sudo systemctl enable --now sauvegarde.timer
systemctl list-timers sauvegarde.timer
```

Si l'heure annoncée est décalée de 11 h, le fuseau n'est pas réglé : `sudo timedatectl set-timezone Pacific/Noumea`. Le snapshot a aussi effacé ce réglage.

## Pannes possibles

| Symptôme | Révélée par | Cause | Correctif |
| --- | --- | --- | --- |
| `Host is unreachable` depuis `alp`, `curl` répond sur `roc` | `sudo firewall-cmd --list-ports` | Port retiré du pare-feu | `--permanent --add-port=8085/tcp`, puis `--reload` |
| Erreur 403 | `ls -Z /srv/intranet`, `sudo ausearch -m avc -ts recent` | Mauvaise étiquette | `sudo restorecon -Rv /srv/intranet` |
| nginx ne démarre plus, `Permission denied` sur le port | `sudo journalctl -u nginx`, `sudo semanage port -l -C` | 8085 retiré de `http_port_t` | `sudo semanage port -a -t http_port_t -p tcp 8085`, puis `restart` |
| La sauvegarde échoue | `sudo journalctl -u sauvegarde`, `ls -l /usr/local/bin` | Script plus exécutable | `sudo chmod 755 /usr/local/bin/sauvegarde.sh` |
| `alp` ne joint plus `roc` | `ip -br addr`, `nmcli connection show lab` | Masque /32 | `sudo nmcli connection modify lab ipv4.addresses 192.168.56.130/24`, puis `up lab` |
| Aucune sauvegarde cette nuit, le service fonctionne à la main | `systemctl list-timers --all`, `systemctl is-enabled sauvegarde.timer` | Timer désactivé | `sudo systemctl enable --now sauvegarde.timer` |

Pour la deuxième panne, `restorecon` suffit parce que la règle `semanage fcontext` existe. Avec `chcon` seul, le stagiaire n'aurait rien eu à restaurer.
