# -*- mode: ruby -*-
# vi: set ft=ruby :
#
# Formation Linux 4 jours : Debian 13, Alpine et Rocky Linux 10.
# Le jour 4 (Docker) se fait sur le poste, sans VM.
#
# Aucun provisionnement : paquets et configuration sont posés à la main
# par les stagiaires pendant les séquences.
#
# Clés optionnelles du tableau `servers` :
#   :auto_config  false = eth1 est branchée mais pas configurée (TP réseau)
#   :disks        disques supplémentaires, un par taille indiquée en Mo
#   :autostart    false = ignorée par `vagrant up` sans nom de machine

require "fileutils"

DISKS_DIR = File.join(__dir__, ".vagrant", "disks")

servers = [
  {
    :hostname    => "deb",
    :ip          => "192.168.56.110",
    :box         => "bento/debian-13",
    :ram         => 2048,
    :cpu         => 2,
    :auto_config => false,
    # TP du jour 1 : ajouter 2048 en fin de liste, puis `vagrant reload deb`
    :disks       => [1024, 1024]
  },
  {
    :hostname => "alp",
    :ip       => "192.168.56.120",
    :box      => "boxomatic/alpine-3.24",
    :ram      => 512,
    :cpu      => 1
  },
  {
    # Jour 3 : à démarrer avec `vagrant up roc`
    :hostname    => "roc",
    :ip          => "192.168.56.130",
    :box         => "bento/rockylinux-10",
    :ram         => 2048,
    :cpu         => 2,
    :auto_config => false,
    :autostart   => false
  },
]

Vagrant.configure("2") do |config|
  # Évite de re-télécharger systématiquement la box
  config.vm.box_check_update = false

  servers.each do |machine|
    config.vm.define machine[:hostname],
                     autostart: machine.fetch(:autostart, true) do |node|
      node.vm.box      = machine[:box]
      node.vm.hostname = machine[:hostname]

      # Réseau host-only pour le lab
      node.vm.network "private_network", ip: machine[:ip],
        auto_config: machine.fetch(:auto_config, true)

      # Ressources VirtualBox
      node.vm.provider "virtualbox" do |vb|
        vb.name = machine[:hostname]
        vb.customize ["modifyvm", :id, "--cpus",   machine[:cpu]]
        vb.customize ["modifyvm", :id, "--memory", machine[:ram]]
        # vb.gui = true   # séquence interface graphique

        # Disques supplémentaires (stockage, LVM, TP du jour 1).
        # `config.vm.disk` n'est pas utilisé : dès qu'un snapshot existe, il
        # tente de recréer les disques et `vagrant reload` échoue
        # (https://github.com/hashicorp/vagrant/issues/13352).
        # Ici un disque n'est créé et branché que si son fichier n'existe pas.
        (machine[:disks] || []).each_with_index do |size, i|
          disk = File.join(DISKS_DIR, "#{machine[:hostname]}-data#{i + 1}.vdi")
          next if File.exist?(disk)

          FileUtils.mkdir_p(DISKS_DIR)
          vb.customize ["createmedium", "disk", "--filename", disk,
                        "--size", size, "--format", "VDI"]
          vb.customize ["storageattach", :id,
                        "--storagectl", "SATA Controller",
                        "--port", i + 1, "--device", 0,
                        "--type", "hdd", "--medium", disk]
        end
      end
    end
  end
end
