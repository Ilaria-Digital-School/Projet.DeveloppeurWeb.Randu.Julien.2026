# Tableau de veille technologique

**Projet :** ResaHôtel.com  
**Mise à jour :** 10 décembre 2026

Ce tableau récapitule les langages, bibliothèques et outils utilisés dans le
projet, leur usage et les ressources officielles à consulter pour suivre leur
évolution.

| Catégorie | Technologie ou outil | Utilisation dans le projet | Description | Source de veille |

------------------------------------------------------

| Langage | HTML5 | Pages du site dans `index.html` et `Pages/` | Structure le contenu et les formulaires affichés dans le navigateur. | [MDN — HTML](https://developer.mozilla.org/fr) 

------------------------------------------------------

| Langage | CSS3 | `assets/CSS/style.css` | Définit la présentation, la mise en page et l'apparence du site. | [MDN — CSS](https://developer.mozilla.org/fr)

------------------------------------------------------

| Langage | JavaScript | Scripts dans `assets/js/` | Gère les interactions, les formulaires, certaines données du navigateur et les appels à l'API. | [MDN — JavaScript](https://developer.mozilla.org/fr)

------------------------------------------------------

| Langage | Python 3 | API et scripts dans `backend/` | Implémente la logique serveur, l'accès aux données et les opérations d'administration. | [Documentation Python](https://docs.python.org/fr/3/)

------------------------------------------------------

| Langage | SQL | `resahotel_complet.sql` | Crée et alimente la base de données ; sert aux opérations sur les hôtels, chambres, comptes et réservations. | [Documentation MySQL](https://dev.mysql.com/doc/)

------------------------------------------------------

| Framework front-end | Bootstrap 5.3.8 | Pages HTML qui chargent Bootstrap depuis jsDelivr | Fournit des composants et une grille responsive pour faciliter la mise en page du site. | [Documentation Bootstrap](https://getbootstrap.com/docs/)

------------------------------------------------------

| Framework back-end | Flask 3.1.3 | Variante d'API dans `backend/app.py` | Framework Python utilisé pour définir les routes et réponses HTTP de l'API. Le projet fournit aussi une variante sans Flask. | [Documentation Flask](https://flask.palletsprojects.com/)

------------------------------------------------------

| Base de données | MySQL | Base `resahotel` | Stocke les données persistantes de l'application, notamment les hôtels, les chambres, les utilisateurs et les réservations. | [Documentation MySQL](https://dev.mysql.com/doc/)

------------------------------------------------------

| Connecteur | mysql-connector-python | Connexions depuis `backend/` vers MySQL | Permet au code Python de se connecter à la base et d'exécuter des requêtes. | [Documentation MySQL Connector/Python](https://dev.mysql.com/doc/connector-python/en/)

------------------------------------------------------

| Sécurité | PyJWT et JWT | Authentification et accès aux routes protégées | Crée et vérifie les jetons transmis par l'API pour identifier une session et contrôler l'accès. | [Documentation PyJWT](https://pyjwt.readthedocs.io/en/stable/) 

------------------------------------------------------

| Sécurité | bcrypt | `backend/utilisateur.py` et scripts d'administration | Hache les mots de passe avant leur stockage et permet de vérifier les mots de passe lors de la connexion. | [Documentation bcrypt](https://pypi.org/project/bcrypt/)

------------------------------------------------------

| Configuration | python-dotenv | Chargement des paramètres de `backend/.env` | Charge les variables d'environnement nécessaires, notamment la connexion à MySQL et la clé JWT. | [Documentation python-dotenv](https://saurabh-kumar.com/python-dotenv/)

------------------------------------------------------

| Outil de développement | MySQL Workbench | Import et sauvegarde de la base SQL | Interface graphique recommandée dans la documentation du projet pour gérer et sauvegarder la base. | [Documentation MySQL Workbench](https://dev.mysql.com/doc/workbench/en/)

------------------------------------------------------

| Outil de développement | Serveur HTTP Python | Test local du site sur le port 5500 | Sert les fichiers du front-end en local pendant le développement. | [Documentation Python — http.server](https://docs.python.org/fr/3/library/http.server.html)

------------------------------------------------------

| Outil de qualité | Lighthouse | Captures de rapports dans `docs/Lighthouse/` | Évalue notamment les performances, l'accessibilité et les bonnes pratiques d'une page web. | [Documentation Lighthouse](https://developer.chrome.com/docs/lighthouse/overview/)

------------------------------------------------------

| Outil de qualité | Validateur W3C | Dossier `docs/Validateur-W3C/` | Vérifie la conformité du balisage HTML aux règles du standard. | [Nu HTML Checker](https://validator.w3.org/nu/)

------------------------------------------------------

| Outil de qualité | WAVE | Dossier `docs/Wave/` | Aide à repérer des problèmes d'accessibilité sur les pages web. | [WAVE Web Accessibility Evaluation Tool](https://wave.webaim.org/)

------------------------------------------------------

## Suivi conseillé

- Consulter les documentations officielles avant une mise à jour majeure.
- Vérifier la compatibilité des versions avec le projet et ses dépendances.
- Après une mise à jour, tester les pages, les appels API, l'accès à MySQL et
  les fonctions d'authentification.
- Mettre à jour ce tableau lorsque les technologies, leurs versions ou leur
  utilisation dans le projet changent.
