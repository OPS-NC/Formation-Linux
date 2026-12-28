# J1 · 4. Interface graphique légère sous Debian

**Durée :** 30 min · **VM :** `deb`

**Objectif :** savoir de quoi est fait un bureau Linux et l'installer ou le retirer proprement.

## Les briques

| Brique | Rôle | Exemples |
| --- | --- | --- |
| Affichage | Dessine à l'écran, reçoit clavier et souris | Serveur X11 (Xorg), compositeur Wayland |
| Compatibilité | Fait tourner les applications X11 sous Wayland | XWayland |
| Gestionnaire de connexion | Écran d'accueil, ouvre la session | LightDM, GDM, SDDM |
| Environnement de bureau | Panneaux, fenêtres, réglages, applications | GNOME, KDE, XFCE, LXQt |
| Gestionnaire de fenêtres seul | Le strict minimum | i3, Openbox |

Le bureau est un ensemble de paquets comme les autres, et un serveur s'en passe.

## TP : installer XFCE

```bash
sudo apt update
sudo apt install --no-install-recommends xfce4 xfce4-terminal lightdm xserver-xorg
sudo systemctl set-default graphical.target
```

`--no-install-recommends` évite les paquets simplement conseillés. Le serveur d'affichage en fait partie, d'où `xserver-xorg` ajouté explicitement : sans lui, LightDM n'a rien pour dessiner. L'émulateur de terminal, `xfce4-terminal`, n'est pas non plus une dépendance d'`xfce4`. Comptez une centaine de Mo à télécharger et un peu plus de 200 paquets.

Sur le poste, décommentez dans le `Vagrantfile` :

```ruby
vb.gui = true
```

```bash
vagrant reload deb
```

Une fenêtre VirtualBox s'ouvre. Connectez-vous avec `vagrant` / `vagrant`.

> **Piège :** la VM est en clavier américain. Sur un clavier français, `vagrant` se tape `vqgrqnt`. Une fois dans la session, `setxkbmap fr` corrige la disposition.

Ouvrez un terminal dans la session graphique (icône de la barre du bas, ou `Alt-F2` puis `xfce4-terminal`) :

```bash
echo $XDG_SESSION_TYPE
loginctl
systemctl status lightdm
```

Notez le type de session obtenu. Est-ce X11 ou Wayland ? Combien de sessions `loginctl` montre-t-il, et pourquoi ?

## Revenir au mode texte

```bash
sudo systemctl set-default multi-user.target
```

Remettez `# vb.gui = true` en commentaire, puis `vagrant reload deb`. XFCE reste installé mais ne démarre plus.

Pour le retirer tout à fait :

```bash
sudo apt purge xfce4 xfce4-terminal lightdm xserver-xorg
sudo apt autoremove --purge
```

## Discussion

Quand une interface graphique se justifie-t-elle sur un serveur ? Pesez la mémoire occupée, le nombre de paquets à maintenir à jour, la surface d'attaque, et les alternatives : SSH, interface web.

---

Suite : [5. Systèmes de fichiers](05-systemes-de-fichiers.md) · Corrigé : [jour 1](../corriges/jour-1.md#4-interface-graphique)
