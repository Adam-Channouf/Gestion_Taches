taches = []
terminees = []

while True:
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer une tâche comme terminée")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        titre = input("Titre de la tâche : ").strip()

        if titre == "":
            print("Erreur : le titre ne peut pas être vide.")
        else:
            taches.append(titre)
            terminees.append(False)
            print("Tâche ajoutée avec succès.")

    elif choix == "2":
        if len(taches) == 0:
            print("Aucune tâche enregistrée.")
        else:
            print("\n=== LISTE DES TÂCHES ===")
            i = 0
            while i < len(taches):
                statut = "Terminée" if terminees[i] else "À faire"
                print(i + 1, "-", taches[i], "-", statut)
                i = i + 1

    elif choix == "3":
        mot_cle = input("Mot-clé à rechercher : ").strip()

        if mot_cle == "":
            print("Erreur : le mot-clé ne peut pas être vide.")
        else:
            trouve = False
            i = 0

            while i < len(taches):
                if mot_cle.lower() in taches[i].lower():
                    print("Tâche trouvée :")
                    statut = "Terminée" if terminees[i] else "À faire"
                    print(i + 1, "-", taches[i], "-", statut)
                    trouve = True
                i = i + 1

            if trouve == False:
                print("Aucune tâche correspondante.")

    elif choix == "4":
        if len(taches) == 0:
            print("Aucune tâche à modifier.")
        else:
            i = 0
            while i < len(taches):
                print(i + 1, "-", taches[i])
                i += 1

            try:
                numero = int(input("Numéro de la tâche à modifier : "))
                if 1 <= numero <= len(taches):
                    nouveau_titre = input("Nouveau titre : ").strip()
                    if nouveau_titre == "":
                        print("Erreur : le titre ne peut pas être vide.")
                    else:
                        taches[numero - 1] = nouveau_titre
                        print("Tâche modifiée avec succès.")
                else:
                    print("Numéro de tâche inexistant.")
            except ValueError:
                print("Veuillez entrer un numéro valide.")

    elif choix == "5":
        if len(taches) == 0:
            print("Aucune tâche à supprimer.")
        else:
            i = 0
            while i < len(taches):
                print(i + 1, "-", taches[i])
                i += 1

            try:
                numero = int(input("Numéro de la tâche à supprimer : "))
                if 1 <= numero <= len(taches):
                    confirmation = input("Confirmer la suppression (o/n) : ").lower()
                    if confirmation == "o":
                        taches.pop(numero - 1)
                        terminees.pop(numero - 1)
                        print("Tâche supprimée.")
                    else:
                        print("Suppression annulée.")
                else:
                    print("Numéro de tâche inexistant.")
            except ValueError:
                print("Veuillez entrer un numéro valide.")

    elif choix == "6":
        if len(taches) == 0:
            print("Aucune tâche à terminer.")
        else:
            i = 0
            while i < len(taches):
                statut = "Terminée" if terminees[i] else "À faire"
                print(i + 1, "-", taches[i], "-", statut)
                i += 1

            try:
                numero = int(input("Numéro de la tâche à marquer comme terminée : "))
                if 1 <= numero <= len(taches):
                    terminees[numero - 1] = True
                    print("Tâche marquée comme terminée.")
                else:
                    print("Numéro de tâche inexistant.")
            except ValueError:
                print("Veuillez entrer un numéro valide.")

    elif choix == "0":
        print("Au revoir !")
        break

    else:
        print("Option invalide. Veuillez réessayer.")
