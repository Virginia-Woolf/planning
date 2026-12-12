# Planning de la médiathèque — source modulaire

Ce projet est une réorganisation du fichier HTML source en fichiers de développement lisibles et un constructeur sans dépendance externe. Le résultat publié reste une page unique, avec les feuilles de style et scripts intégrés. Les scripts restent des scripts classiques (pas de modules ES ni de mécanisme d’import à l’exécution), ce qui conserve les variables globales et leur ordre d’exécution.

## Structure

- `src/index.template.html` — document HTML avec directives `<!-- @include ... -->` pour insérer à la construction.
- `src/css/` — trois blocs CSS repris dans leur ordre d’origine.
- `src/js/00-initial-data.js` — données d’initialisation.
- `src/vendor/xlsx.full.min.js` — bibliothèque SheetJS embarquée, conservée sans modification.
- `src/js/app/` — fragments séquentiels de l’IIFE de l’application; ce sont des parties d’un même script et non des fichiers à charger indépendamment.
- `build.py` — développe les directives dans l’ordre explicite du template.
- `dist/index.html` — fichier autonome résultant, prêt à être ouvert localement ou publié.

## Ordre d’assemblage

Dans le document final :

1. CSS : `00-base.css`, `10-calendar.css`, `20-overrides.css`.
2. Scripts : `00-initial-data.js`, puis `vendor/xlsx.full.min.js`, puis le contenu des fichiers `src/js/app/` dans l’ordre lexicographique des préfixes `00` à `09` : état/amorce; équipe et configuration UI; configuration et classeurs; trame/import Excel; règles de planification; génération du planning; récapitulatif et outils d’affectation; rendu et export du planning; données intégrées et notes de sécurité; authentification/Supabase et sauvegarde; calendrier/historique; administration et initialisation.
3. Les trois scripts Cloudflare Insights présents dans la source restent à leur place et inchangés.

Les fragments de l’IIFE doivent rester concaténés, dans cet ordre, dans la même balise `<script>` : ils partagent les variables lexicales privées de cette portée. Le constructeur ne les transforme pas en scripts séparés dans le document généré.

## Construire

Depuis ce répertoire :

```sh
python3 build.py
```

Le résultat est `dist/index.html`. Le script utilise uniquement la bibliothèque standard Python.

## Publier sur GitHub Pages

- **Publication racine** : copier `dist/index.html` à la racine du dépôt et le renommer `index.html` (ou publier directement le contenu `dist/` comme racine choisie pour Pages).
- **Publication depuis `docs/`** : copier `dist/index.html` dans `docs/index.html`, puis configurer GitHub Pages pour servir le dossier `/docs` depuis la branche choisie.

La page reste autonome côté fichiers (CSS, JavaScript et SheetJS en ligne). Les fonctions dépendant de services externes, notamment Supabase, gardent le comportement de la source et nécessitent leur accès réseau/configuration habituelle.

## Tailles de la source (planning_v01.html)

Taille initiale : 1,071,459 octets. Le balisage de l’interface avant le premier script représente environ 10,950 octets. Les styles inline font 23,831, 1,053 et 1,238 octets. Les trois scripts internes font 10,033 octets (données initiales), 881,727 octets (SheetJS) et 141,147 octets (IIFE de l’application). La source comporte également trois scripts externes Cloudflare Insights, chacun avec un élément de 360 octets et sans corps inline. Le balisage et les espaces de remplacement du template peuvent faire varier légèrement la taille construite.
