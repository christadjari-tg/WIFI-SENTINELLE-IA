# Sécurité

- Par défaut, le serveur écoute uniquement sur 127.0.0.1.
- Ne pas exposer l'API sans authentification et TLS adaptés.
- Ne jamais exécuter une chaîne fournie par un modèle IA dans un shell.
- Les opérations privilégiées devront être implémentées par liste blanche.
- Les tests actifs sont réservés aux environnements autorisés.
- Les données sensibles ne doivent pas être envoyées à un fournisseur distant sans consentement.
