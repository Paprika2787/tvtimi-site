# tvtimi-site

Pages publiques de [TvTimi](https://tvtimi.fr), en français, anglais et espagnol : conditions d'utilisation, politique de confidentialité, mentions légales, suppression du compte et contact. Publiées par GitHub Pages.

Les textes vivent dans `src/*.md` ; `python3 build.py` génère toutes les pages, accueil et 404 comprises. Après une modification des conditions d'utilisation ou de la politique de confidentialité : changer `VERSION` dans `build.py` (les six textes l'affichent par le marqueur `{version}`) et `LegalDocuments.version` dans l'app, à la même date.
