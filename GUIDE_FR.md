# Ton premier projet IA sur GitHub — guide de Rachid

## 1. Tester sans programmer (2 minutes)

- Décompresse l'archive.
- Ouvre index.html dans ton navigateur.
- Clique sur « Load sample », puis « Generate test plan ».
- Observe les cas de connexion valides, invalides, et les valeurs limites 4/5.
- Télécharge le CSV avec « Export CSV ».
- Saisis une autre exigence : le mode hors ligne crée des gabarits génériques, pas une analyse sémantique.

## 2. Publier le code (5–10 minutes)

1. Crée un compte sur https://github.com/signup et confirme ton e-mail.
2. Connecte-toi puis crée un dépôt sur https://github.com/new.
3. Repository name : autonomous-qa-agent
4. Description : AI-assisted QA agent for risk analysis, test-case generation and self-review.
5. Choisis Public si tu veux que les recruteurs puissent voir le code. Ne coche pas l'ajout automatique de README.
6. Clique sur Create repository, puis sur uploading an existing file (ou Add file > Upload files).
7. Dépose les fichiers décompressés à la racine du dépôt, pas le ZIP. Inclure .gitignore si visible.
8. Clique sur Commit changes. Message : Initial AI-assisted QA agent prototype.
9. Pour proposer une démonstration web gratuite, dans Settings > Pages, choisis Deploy from a branch, main, / (root) puis Save. Une fois que GitHub affiche l'URL de publication, partage-la.
10. Attention : GitHub Pages n'exécute pas Python. Il héberge uniquement la démonstration hors ligne.

## 3. Tester le véritable agent IA (option facultative)

Installe Python, ouvre le dossier du projet et le terminal. Exécute python server.py (ou python3 server.py). Si tu as une clé API OpenAI, colle-la uniquement dans l'invite masquée du terminal. Ne l'ajoute jamais au code ou à GitHub. Sans clé, appuie simplement sur Entrée pour le mode démonstration. La connexion à OpenAI peut entraîner des frais ; regarde d'abord les tarifs et les limites de ton compte API.

L'agent analyse les critères, génère les cas de test, examine les lacunes, puis décide s'il doit réaliser une révision. Maximum cinq appels par analyse. Vérifie que le bandeau indique « OpenAI · AI mode ». Ce mode reste à valider avec une vraie clé.

## 4. Comment présenter le projet en entretien (45 secondes)

« J'ai piloté le développement assisté par IA d'un prototype d'agent QA. J'ai défini le besoin : transformer une exigence logicielle en scénarios de test et identifier les risques et les zones d'ambiguïté. J'ai utilisé ChatGPT et Codex pour générer le code, la documentation et les tests automatisés. L'agent prévoit une revue de ses propres propositions et une révision limitée. Je sais que les réponses générées doivent être vérifiées et que concevoir un test ne signifie pas l'avoir exécuté. Ce projet me permet de développer mon autonomie et de relier mes compétences ISTQB aux systèmes d'IA. »

## 5. Ton travail personnel avant de partager

- Lire et comprendre le README.
- Comparer les tests de l'exemple avec les critères de connexion.
- Identifier une lacune : la durée du verrouillage n'est pas définie.
- Vérifier les cas limites : 4 puis 5 tentatives.
- Ajouter tes propres exigences et documenter ce que l'agent réussit ou manque.
- Lancer les tests automatisés : python -m unittest -v.
- Lorsque tu as réellement testé le mode OpenAI, documenter tes résultats et les imperfections.
