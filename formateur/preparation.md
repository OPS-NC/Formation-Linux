# Formateur · Préparation

## Une semaine avant

- [ ] Dérouler le lab de bout en bout sur un poste identique à ceux des stagiaires, les deux jours compris, en s'appuyant sur [l'état de validation](a-valider.md).
- [ ] Refaire à la main chaque installation de paquets du tableau ci-dessous, pour mesurer sa durée sur le réseau de la salle.
- [ ] Télécharger les deux boxes :

  ```bash
  vagrant box add bento/debian-13 --provider virtualbox
  vagrant box add boxomatic/alpine-3.24 --provider virtualbox
  ```

- [ ] Copier les fichiers `.box` sur clé USB pour les salles à faible débit (environ 1,1 Go pour Debian, 110 Mo pour Alpine), à installer avec `vagrant box add --name <nom> fichier.box`.
- [ ] Préparer la VM de démonstration de l'installateur Debian (ISO netinst), un instantané par étape, une VM pour `setup-alpine`, et une VM avec XFCE.
- [ ] Envoyer les prérequis poste : VirtualBox et Vagrant installés, virtualisation activée dans le BIOS, 8 Go de RAM, 15 Go de disque libre.
- [ ] Donner aux stagiaires l'accès au dépôt, privé, ou leur distribuer une archive sans `corriges/` ni `formateur/`.

## La veille

- [ ] Tester le réseau de la salle : accès aux miroirs Debian et Alpine, proxy éventuel.
- [ ] Mettre en place un cache APT (`apt-cacher-ng`) sur le poste formateur si le débit est limité.
- [ ] Imprimer les fiches de `fiches/` (cinq exemplaires de la fiche de diagnostic par stagiaire) et les grilles des deux TP.

## Installations faites à la main

| Séquence | VM | Commande |
| --- | --- | --- |
| J1 · 4. Interface graphique | `deb` | `sudo apt install --no-install-recommends xfce4 xfce4-terminal lightdm xserver-xorg` |
| J1 · 6. Stockage | `deb` | `sudo apt install fdisk dosfstools xfsprogs parted gdisk` |
| J1 · 7. Utilisateurs | `alp` | `sudo adduser formation` (compte réutilisé le jour 2) |
| J2 · 1. Services | `alp` | `sudo apk add nginx` |
| J2 · 3. Dépannage | `deb` | `sudo apt install bind9-dnsutils traceroute mtr-tiny tcpdump netcat-openbsd curl` |
| TP final | `deb` | `sudo apt install nginx` |
