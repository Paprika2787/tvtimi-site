# Politique de confidentialité de TvTimi

Version du {version}.

TvTimi est une application mobile gratuite pour suivre les séries et les animés que tu regardes. Cette page explique quelles données l'application utilise, pourquoi, combien de temps, et comment exercer tes droits.

## Qui est responsable de tes données

P.Dev, qui édite TvTimi à titre non professionnel (voir les [mentions légales](/mentions-legales)). Pour toute question ou demande sur tes données : contact@tvtimi.fr.

## Les données que TvTimi utilise

Ton compte : ton adresse e-mail, ton mot de passe (Supabase n'en garde qu'une empreinte, qui ne permet pas de le retrouver), la langue de l'application au moment de l'inscription, et ton prénom si tu choisis de l'indiquer.

Ta connexion : pour chaque session ouverte, Supabase garde l'adresse IP et le type d'appareil qui l'ont ouverte. Il tient aussi un journal des connexions (inscription, connexion, nouveau mot de passe) avec les mêmes informations.

Ton suivi : les œuvres de ta bibliothèque et leur statut, les épisodes marqués comme vus, tes notes par épisode et par œuvre.

Ton accord aux conditions : la version des conditions d'utilisation et de cette politique que tu as acceptée, avec la date.

Des journaux techniques : quand une erreur survient dans l'application, un court message technique est enregistré avec l'identifiant de ton compte, pour comprendre et corriger le problème. Il ne contient ni ton e-mail ni ton mot de passe.

Des compteurs d'utilisation : pour éviter les abus, le serveur compte les recherches, les ajouts, les exports et les demandes de suppression faits avec ton compte.

Tes recherches : le texte que tu tapes dans la recherche est envoyé à TMDB par les serveurs de TvTimi, sans ton identité. Les résultats sont gardés en cache 36 heures au plus, sans lien avec ton compte.

Les affiches : ton téléphone les télécharge depuis image.tmdb.org, le site d'images de TMDB, qui reçoit alors l'adresse IP de ton téléphone.

Les rapports de plantage : si tu as accepté, dans les réglages de ton téléphone, de partager des données d'analyse avec les développeurs, Apple ou Google peuvent nous transmettre des rapports de plantage de TvTimi. Ils ne contiennent ni ton e-mail ni l'identifiant de ton compte, et relèvent des règles de confidentialité d'Apple ou de Google.

TvTimi ne collecte pas ta position, tes contacts ni tes photos. Il n'y a ni publicité, ni mesure d'audience, ni traceur publicitaire.

## Ce qui reste sur ton téléphone

- Une copie de ta bibliothèque, de ton suivi et des modifications pas encore envoyées, dans une base locale, pour que l'application marche hors ligne. Elle est effacée quand tu te déconnectes.
- Ta session et un code temporaire qui sert à confirmer ton e-mail ou à choisir un nouveau mot de passe (PKCE), dans le stockage sécurisé du système (Trousseau sur iPhone, stockage chiffré sur Android). Ta session est effacée quand tu te déconnectes.
- Les affiches déjà affichées, dans le cache d'images de l'application, que le système peut vider.
- Tes préférences d'affichage, comme le tri de ta bibliothèque, dans la base locale. Elles restent après la déconnexion.
- Le dernier export de tes données, dans un dossier temporaire de l'application. Il est remplacé au prochain export, et le système peut le vider.

## Pourquoi, et sur quelle base

Créer et faire fonctionner ton compte, garder ta bibliothèque et ton suivi d'un appareil à l'autre, t'envoyer les e-mails de confirmation et de nouveau mot de passe, chercher et afficher le catalogue : c'est nécessaire au service que tu demandes en créant un compte (exécution du contrat).

Garder la preuve de ton accord aux conditions : c'est notre intérêt légitime à pouvoir montrer ce que tu as accepté.

Les sessions et le journal des connexions, les journaux techniques, les compteurs d'utilisation et les rapports de plantage : notre intérêt légitime à garder une application qui marche, sûre et protégée des abus.

## Combien de temps

Tes données de compte, de suivi et d'accord sont gardées tant que ton compte existe. Quand ton compte est supprimé, elles sont effacées immédiatement de la base ; une copie dans une sauvegarde disparaît sous 30 jours.

Les journaux techniques sont effacés automatiquement au bout de 90 jours, et avec ton compte s'il est supprimé avant. Les compteurs d'utilisation sont effacés sous deux jours. Une session est effacée quand tu te déconnectes ou que ton compte est supprimé.

Le journal des connexions de Supabase est gardé au plus 28 jours, et les e-mails que Resend t'a envoyés 30 jours.

## Qui y a accès

Personne d'autre que toi ne voit ta bibliothèque ou tes notes. Nous ne vendons ni ne louons aucune donnée.

Ces services reçoivent des données pour faire fonctionner TvTimi :

| Service | Données reçues | Localisation | Contrat | Transfert hors de l'Union européenne |
|---|---|---|---|---|
| Supabase (Supabase Pte. Ltd., Singapour) : héberge les comptes et les données | les données du compte, de la connexion, du suivi et de l'accord, les journaux techniques et les compteurs | Irlande (Union européenne), région eu-west-1 | accord de traitement des données de Supabase (version du 1er août 2026), qui fait partie de ses conditions | clauses contractuelles types de la Commission européenne, prévues par cet accord |
| Resend (Plus Five Five, Inc.) : envoie les e-mails de confirmation et de nouveau mot de passe | ton adresse e-mail et le contenu de ces e-mails | envoi depuis l'Irlande (région eu-west-1) ; les données peuvent être gardées hors de l'Union européenne | accord de traitement des données de Resend (version du 31 décembre 2025), qui fait partie de ses conditions | clauses contractuelles types de la Commission européenne et Data Privacy Framework UE-États-Unis, prévus par cet accord |
| TMDB (TiVo Platform Technologies LLC, groupe Xperi) : fournit le catalogue et les affiches | le texte de tes recherches, depuis nos serveurs et sans ton identité ; l'adresse IP de ton téléphone quand il télécharge une affiche | serveurs dans plusieurs pays, dont les États-Unis ([politique de confidentialité de TMDB](https://www.themoviedb.org/privacy-policy)) | conditions d'utilisation de l'API de TMDB (version du 20 octobre 2023) | Data Privacy Framework UE-États-Unis : [certification de Xperi Inc.](https://www.dataprivacyframework.gov/participant/5433), qui couvre TiVo Platform Technologies LLC |
| GitHub (GitHub, Inc.) : publie le site tvtimi.fr, dont cette page | l'adresse IP de l'appareil qui ouvre une page du site | États-Unis | aucun : GitHub en est responsable ([sa déclaration de confidentialité](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement)) | Data Privacy Framework UE-États-Unis et clauses contractuelles types de la Commission européenne |

Supabase et Resend sont nos sous-traitants : ils ne traitent ces données que sur nos instructions. TMDB et GitHub traitent l'adresse IP pour leur propre compte, selon leur politique de confidentialité.

## Tes droits

Tu peux à tout moment :

- consulter et télécharger tes données : Profil, Exporter mes données (un fichier JSON) ;
- corriger ton prénom : Profil, Modifier mon profil ;
- supprimer ton compte et toutes tes données : Profil, Supprimer mon compte ;
- demander l'accès, la rectification, l'effacement, la limitation ou t'opposer à un traitement, en écrivant à contact@tvtimi.fr. Nous répondons sous un mois.

L'export ne contient pas les journaux techniques : ce sont des messages d'erreur internes, effacés au bout de 90 jours.

Si tu estimes que tes droits ne sont pas respectés, tu peux adresser une réclamation auprès de la CNIL (cnil.fr), l'autorité française de protection des données, ou auprès de l'autorité du pays où tu vis.

## Sécurité

Les échanges entre l'application et les serveurs sont chiffrés. Chaque compte n'accède qu'à ses propres données, contrôle appliqué par la base elle-même.

## Âge minimum

TvTimi est réservé aux personnes de 15 ans et plus.

## Changements

Si cette politique change, sa version et sa date changent en haut de cette page. Pour un changement important, l'application te le signale avant qu'il ne s'applique.

## Contact

contact@tvtimi.fr
