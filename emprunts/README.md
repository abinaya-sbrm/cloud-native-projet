# Service `emprunts` (à venir — palier 4, 14/20)

Ce service enregistrera qui emprunte quel livre. Il appellera le service `livres`
(POST /livres/{id}/emprunter) pour vérifier qu'il reste un exemplaire.
