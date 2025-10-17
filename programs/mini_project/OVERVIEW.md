# Système de gestion de bibliothèque
Un système de gestion de bibliothèque avec emprunts, réservations, et notifications.

# Fonctionnalités demandées 
- Un utilisateur peut emprunter un livre (si disponible).
- Si le livre n’est pas disponible, l’utilisateur peut le réserver et sera notifié quand il sera rendu.
- La bibliothèque est un Singleton (une seule instance).
- Utilise des propriétés pour protéger les attributs (ex : isbn ne peut pas être modifié après création).
- Ajoute des décorateurs pour logger les emprunts/retours (ex : @log_action).
- Gère les erreurs (ex : emprunt d’un livre déjà emprunté).