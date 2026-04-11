<h1 style="text-align:center; font-weight:bold; font-size:32px;">Netflix Insights: Data-Driven Content Strategy 2021</h1>


<h2 style="text-align:center; color: gray;">1. Veille Technologique (AI Watch)/h2>

1.Qu'est-ce que l'IA ?

*L’intelligence artificielle est un domaine de l’informatique qui vise à :

*Créer des systèmes capables d’apprendre.

*Analyser des données.

Effectuer des tâches qui nécessitent habituellement l’intelligence humaine, comme comprendre le langage, reconnaître des images ou prendre des décisions.

Certaines IA prédisent un mot, une question et donnent une réponse quoi qu'il arrive car elles sont entraînées pour ça (Machine Learning). Cela permet de performer quand on maîtrise un domaine et d'optimiser son temps.

**Qu'est-ce que le Machine Learning ?**

*C’est une branche de l’intelligence artificielle qui consiste à entraîner un modèle informatique à partir de données afin qu’il puisse apprendre des modèles (patterns) et faire des prédictions ou prendre des décisions sans être explicitement programmé pour chaque cas.

Exemple : On peut entraîner un modèle en lui montrant un grand nombre d’images ou de données afin qu’il apprenne à reconnaître une pathologie, identifier un objet ou prédire un résultat.

2.**Le Prétraitement**
La data dont nous disposons est la plupart du temps non adaptée. Il faut donc préalablement la traiter avant de l'utiliser : on parle de preprocessing ou de couche de prétraitement.

Objectif : Transformer la data brute en un format plus pertinent pour l'analyse et l'entraînement.

**Les 4 étapes clés : Nettoyage, intégration, transformation et réduction. C'est indispensable pour améliorer la qualité et les performances des modèles.**

Analyse des Données
Analyse Descriptive : Interprétation statistique utilisée pour analyser des données historiques afin d’identifier des modèles et des relations. Elle consiste à trouver un sens aux données pour décrire un événement ou un phénomène.

3. **Focus Secteur : L'IA dans la Santé**
Source : Commission Européenne - AI in Healthcare

Dans le domaine de la santé, nous utilisons des outils comme MedGPT (dédié aux pros de santé avec données stockées en France).

Avantages principaux :

Gestion hospitalière : Prévoir l'admission des patients, optimiser l'utilisation des lits, du personnel et des équipements.

Diagnostic : Amélioration de l'exactitude et détection précoce (traitements moins invasifs et plus rentables).

Recherche Pharmaceutique : Découverte de molécules, optimisation des dosages et analyse des essais cliniques pour réduire les coûts et le temps de développement.

Santé Publique : Détection de tendances et prévisions d'épidémies.

Défis & Régulation : L'intégration de l'IA nécessite des données de qualité, la protection des données personnelles et la confiance des médecins.

L'AI Act (2024) : L'Union européenne impose des systèmes sûrs, une supervision humaine et une transparence totale pour les systèmes médicaux considérés comme "à haut risque".


<h2 style="text-align:center; color: gray;">Analyse du Projet Netflix (Contexte & Données)</h2>

Contexte : Exploration du dataset Netflix 2021 pour définir une stratégie de contenu basée sur la donnée.

Données & Méthodologie :

Exploration : Analyse des variables (Type, Pays, Rating, Durée, Genre).

Nettoyage : Utilisation des fonctions .str.strip(), .str.replace(), .fillna().

Traitement Avancé : Utilisation de .explode() pour le traitement des co-réalisations afin de garantir l'équité des données et .pd.to_datetime() pour l'analyse temporelle.

💡 4. Observations & Conclusions Stratégiques
A. Saisonnalité (Forecasting)
On remarque que les ajouts au catalogue se situent majoritairement en début d’année scolaire (Septembre à Décembre) avec une moyenne de 200 films/mois.

Stratégie de Rétention : Les journées raccourcissent, les gens ont besoin de divertissement. On ajoute massivement du contenu pour éviter le désabonnement (Churn).

Action : Optimiser les lancements stratégiques en Octobre ou Décembre.

B. Stratégie de Production
Internationalisation : La tendance est aux films internationaux. Cela permet de réduire les coûts en achetant local tout en offrant un accès mondial.

Genres : Mise sur les genres universels (Drames, Comédies, Séries).

C. Développement & Cible
Séries : Investissement massif sur les séries "vie quotidienne/drama" pour favoriser l'identification.

Format : Privilégier des films de 90 à 120 minutes pour optimiser le Watch Time. Un film terminé est un film réussi.

Cible : Focus sur les Adultes et Adolescents (TV-MA / TV-14) car ce sont les abonnés payants et ceux qui génèrent le plus d'engagement sur les réseaux sociaux grâce à une grande liberté de création.

Conclusion Finale
Cette stratégie basée sur les données de 2021 a permis de poser les bases du Netflix que nous connaissons aujourd'hui. L'IA continuera d'affiner ces prédictions pour personnaliser l'expérience de nos 200 millions d'abonnés.
