# TP du jour 1 · Un espace partagé persistant

**VM :** `deb` · **Quand :** étapes 1 à 4 pendant la [séquence 6](06-stockage.md), étapes 5 et 6 pendant la [séquence 7](07-utilisateurs-permissions.md)

## Contexte

L'équipe « projet » a besoin d'un espace de stockage partagé sur `deb`. Il doit survivre au redémarrage et n'être accessible qu'à ses membres.

## Travail demandé

1. **Ajouter le disque.** Ajoutez `2048` en fin de liste `:disks` de `deb` dans le `Vagrantfile`, puis `vagrant reload deb`. Identifiez-le avec `lsblk`.
2. **Prendre un point de sauvegarde :** `vagrant snapshot save deb avant-tp`.
3. **Préparer le disque :** une table GPT, une partition unique, un système de fichiers ext4 de label `data`.
4. **Monter le volume** sur `/srv/data` et le déclarer dans `/etc/fstab` par UUID. Validez avec `sudo mount -a`, puis avec `vagrant reload deb`.
5. **Créer les comptes :** le groupe `projet`, `alice` et `bob` qui en sont membres, `carol` qui ne l'est pas. Ceux de la séquence 7 conviennent.
6. **Régler les droits :** `/srv/data` appartient à `root:projet` en mode `2770`.

> Réglez les droits **une fois le volume monté**. Avant le montage, vous modifieriez le répertoire vide qui se trouve dessous.

## Grille de validation

| Critère | Vérification | Résultat attendu | OK |
| --- | --- | --- | --- |
| Disque partitionné et formaté | `lsblk -f` | Une partition ext4 de label `data` | |
| Montage actif après redémarrage | `findmnt /srv/data` | Une ligne, source = la partition du TP | |
| Déclaration robuste | `grep data /etc/fstab` | `UUID=...`, pas de `/dev/sdX1`, option `nofail` | |
| Droits du répertoire | `stat -c '%A %U:%G' /srv/data` | `drwxrws--- root:projet` | |
| Partage entre membres | `sudo -u alice touch /srv/data/a`, `sudo ls -l /srv/data`, puis `sudo -u bob rm /srv/data/a` | Tout réussit, le fichier a le groupe `projet` | |
| Fermeture aux autres | `sudo -u carol ls /srv/data` | `Permission denied` | |

## Questions

1. Pourquoi `bob` peut-il supprimer un fichier créé par `alice` ?
2. Que se passerait-il en mode `0770`, sans le SGID ?
3. Pourquoi `ls /srv/data` échoue-t-il aussi pour `vagrant`, qui a pourtant créé le répertoire ?

## Pour aller plus loin

- Ajoutez les options `noexec,nosuid,nodev` au montage. Prouvez que `noexec` agit.
- Empêchez `bob` de supprimer les fichiers d'`alice`, tout en gardant le partage.
- Refaites l'exercice avec un volume logique LVM.

---

Corrigé : [TP du jour 1](../corriges/tp-jour-1.md) · Demain : [Jour 2](../J2-Services-Reseau/01-services-journaux.md)
