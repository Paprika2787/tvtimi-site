"""Contrôles du HTML généré par build.py (lancés par scripts/verifier-pages.sh).

Les chemins attendus sont écrits ici, indépendamment de build.py : ce sont les URL
de l'app et des fiches des stores. Bibliothèque standard seulement.
"""
import os
import re
import subprocess
import tomllib
import unittest
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
LANGUES = ("fr", "en", "es")

# Sorte de page -> chemin par langue (carte « Site — pages exigées par les stores et la loi »).
CHEMINS = {
    "terms": {"fr": "/cgu", "en": "/en/terms", "es": "/es/terminos"},
    "privacy": {"fr": "/confidentialite", "en": "/en/privacy", "es": "/es/privacidad"},
    "legal-notice": {"fr": "/mentions-legales", "en": "/en/legal-notice", "es": "/es/aviso-legal"},
    "delete-account": {"fr": "/suppression-compte", "en": "/en/delete-account",
                       "es": "/es/eliminar-cuenta"},
    "contact": {"fr": "/contact", "en": "/en/contact", "es": "/es/contacto"},
}
SOURCE_HEBERGEUR = "https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement"
# Textes versionnés, acceptés dans l'app : leur date est LegalDocuments.version (dépôt privé).
VERSIONNES = ("terms", "privacy")
MOIS = {
    "fr": ("janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre",
           "octobre", "novembre", "décembre"),
    "en": ("January", "February", "March", "April", "May", "June", "July", "August", "September",
           "October", "November", "December"),
    "es": ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre",
           "octubre", "noviembre", "diciembre"),
}


def date_en_lettres(iso: str, langue: str) -> str:
    """Date AAAA-MM-JJ écrite comme dans la ligne de version de chaque langue."""
    annee, mois, jour = (int(x) for x in iso.split("-"))
    nom = MOIS[langue][mois - 1]
    if langue == "fr":
        return f"{'1er' if jour == 1 else jour} {nom} {annee}"
    if langue == "en":
        return f"{nom} {jour}, {annee}"
    return f"{jour} de {nom} de {annee}"


class Page(HTMLParser):
    """Titre, liens, pied de page, sélecteur de langue, dates de version, tableaux et texte d'une page."""

    def __init__(self, chemin: Path):
        super().__init__()
        self.titre, self.liens, self.pied, self.selecteur = "", [], [], []
        self.liens_corps, self.versions, self.tableaux = [], [], []
        self._dans = {"title": False, "footer": False, "header": False, "main": False}
        self._texte, self._time, self._cellule, self._region = [], None, None, {}
        self.brut = chemin.read_text(encoding="utf-8")
        self.feed(self.brut)
        self.texte = re.sub(r"\s+", " ", "".join(self._texte))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self._dans:
            self._dans[tag] = True
        if tag == "a" and "href" in a:
            self.liens.append(a["href"])
            if self._dans["main"]:
                self.liens_corps.append(a["href"])
            if self._dans["footer"]:
                self.pied.append(a["href"])
            if self._dans["header"] and "hreflang" in a:
                self.selecteur.append((a["href"], a["hreflang"], a.get("aria-current")))
        if tag == "time":
            self._time = [a.get("datetime"), ""]
        if tag == "div" and a.get("class") == "tableau":
            self._region = a
        if tag == "table":
            self.tableaux.append({"region": self._region, "lignes": []})
        if tag == "tr":
            self.tableaux[-1]["lignes"].append([])
        if tag in ("th", "td"):
            self._cellule = [tag, a.get("scope"), ""]

    def handle_endtag(self, tag):
        if tag in self._dans:
            self._dans[tag] = False
        if tag == "time" and self._time:
            self.versions.append(tuple(self._time)); self._time = None
        if tag in ("th", "td") and self._cellule:
            self._cellule[2] = re.sub(r"\s+", " ", self._cellule[2]).strip()
            self.tableaux[-1]["lignes"][-1].append(tuple(self._cellule)); self._cellule = None

    def handle_data(self, data):
        if self._dans["title"]:
            self.titre += data
        if self._time:
            self._time[1] += data
        if self._cellule:
            self._cellule[2] += data
        self._texte.append(data)


def fichier(url: str) -> Path:
    return RACINE / url.lstrip("/") / "index.html"


def page(sorte: str, langue: str) -> Page:
    return Page(fichier(CHEMINS[sorte][langue]))


def exclusions_jekyll() -> set[str]:
    """Entrées de la clé exclude de _config.yml (commentaires ignorés, jusqu'à la clé suivante)."""
    entrees, dans_exclude = set(), False
    for ligne in (RACINE / "_config.yml").read_text(encoding="utf-8").splitlines():
        if ligne.lstrip().startswith("#") or not ligne.strip():
            continue
        if not ligne.startswith(" "):
            dans_exclude = ligne.split("#")[0].strip() == "exclude:"
        elif dans_exclude and ligne.startswith("  - "):
            entrees.add(ligne[4:].split("#")[0].strip())
    return entrees


def toutes_les_pages():
    """(langue du pied de page, Page) pour les 17 pages attendues."""
    yield "fr", Page(RACINE / "index.html")
    yield "fr", Page(RACINE / "404.html")
    for sorte in CHEMINS:
        for langue in LANGUES:
            yield langue, page(sorte, langue)


class TestAccueil(unittest.TestCase):
    def test_accueil_lie_quinze_pages(self):  # RG1
        liens = set(Page(RACINE / "index.html").liens)
        attendus = {CHEMINS[s][l] for s in CHEMINS for l in LANGUES}
        self.assertEqual(len(attendus), 15)
        self.assertLessEqual(attendus, liens, sorted(attendus - liens))

    def test_titres(self):
        self.assertEqual(Page(RACINE / "index.html").titre, "TvTimi")
        self.assertEqual(Page(RACINE / "404.html").titre, "Page introuvable · TvTimi")
        for sorte in CHEMINS:
            for langue in LANGUES:
                with self.subTest(sorte=sorte, langue=langue):
                    self.assertTrue(page(sorte, langue).titre.endswith(" · TvTimi"))


class TestGabarit(unittest.TestCase):
    def test_pied_de_page(self):  # RG11
        for langue, p in toutes_les_pages():
            attendus = [CHEMINS[s][langue] for s in CHEMINS]
            with self.subTest(titre=p.titre):
                self.assertEqual(p.pied, attendus)

    def test_selecteur_langue(self):  # RG10
        for sorte in CHEMINS:
            for langue in LANGUES:
                with self.subTest(sorte=sorte, langue=langue):
                    attendus = [(CHEMINS[sorte][l], l, "page" if l == langue else None)
                                for l in LANGUES]
                    self.assertEqual(page(sorte, langue).selecteur, attendus)

    def test_seule_adresse_email(self):  # RG3
        adresses = set()
        for _, p in toutes_les_pages():
            adresses |= set(re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", p.brut))
        self.assertEqual(adresses, {"contact@tvtimi.fr"})

    def test_aucun_marqueur_restant(self):
        # Marqueurs remplacés par build.py, et repères de travail [[…]] (valeur à fournir) jamais publiés.
        for _, p in toutes_les_pages():
            with self.subTest(titre=p.titre):
                self.assertNotRegex(p.brut, r"\{(?:editeur|hebergeur|contact|version)\}|\[\[")

    def test_publication_limitee_au_site(self):
        # GitHub Pages (Jekyll) ne publie que le site : sources, outils et notes exclus par _config.yml,
        # sinon README.md et src/*.md deviendraient des pages (marqueurs non remplacés) sur tvtimi.fr.
        exclus = exclusions_jekyll()
        self.assertEqual(exclus, {"src/", "tests/", "scripts/", "build.py", "README.md", "CLAUDE.md"})
        self.assertFalse((RACINE / ".nojekyll").exists())
        site = {"index.html", "404.html", "style.css", "CNAME"}
        site |= {CHEMINS[s][l].lstrip("/") + "/index.html" for s in CHEMINS for l in LANGUES}
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        suivis = subprocess.run(["git", "ls-files"], cwd=RACINE, env=env, check=True,
                                capture_output=True, text=True).stdout.split()
        publies = [f for f in suivis
                   if f not in site and not f.startswith((".", "_"))
                   and not any(f == e or (e.endswith("/") and f.startswith(e)) for e in exclus)]
        self.assertEqual(publies, [], "fichiers suivis publiés sur tvtimi.fr sans faire partie du site")

    def test_url_de_l_app(self):  # RG14
        for url in ("/cgu", "/confidentialite", "/en/terms", "/en/privacy",
                    "/es/terminos", "/es/privacidad"):
            with self.subTest(url=url):
                self.assertTrue(fichier(url).is_file())


class TestMentionsLegales(unittest.TestCase):
    PAYS = {"fr": "États-Unis", "en": "United States", "es": "Estados Unidos"}

    def test_mentions_legales(self):  # RG2
        for langue in LANGUES:
            p = page("legal-notice", langue)
            with self.subTest(langue=langue):
                for attendu in ("P.Dev", "1-1", "GitHub, Inc., 88 Colin P. Kelly Jr. Street, "
                                "San Francisco, CA 94107", self.PAYS[langue], "Supabase Pte. Ltd., 65 Chulia Street",
                                "contact@tvtimi.fr"):
                    self.assertIn(attendu, p.texte)
                self.assertIn(SOURCE_HEBERGEUR, p.liens)
                self.assertIn("mailto:contact@tvtimi.fr", p.liens)
                self.assertNotRegex(p.texte.lower(), r"directeur|director")
                self.assertNotRegex(p.texte.lower(), r"t[ée]l[ée]phone|phone|tel[ée]fono|t[ée]l\.")
                self.assertNotRegex(p.texte, r"\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}")
                self.assertNotRegex(p.texte, r"(?:\+33\s?|0)[1-9](?:[ .-]?\d{2}){4}")

    def test_legal_profil_dans_page(self):  # RG16
        legal = tomllib.loads((RACINE / ".socle/projet.toml").read_text(encoding="utf-8"))["legal"]
        self.assertEqual(legal["editeur"], "P.Dev")
        self.assertEqual(legal["contact"], "contact@tvtimi.fr")
        for langue in LANGUES:
            with self.subTest(langue=langue):
                texte = page("legal-notice", langue).texte
                for cle in ("editeur", "contact", "hebergeur"):
                    self.assertIn(legal[cle], texte)


class TestSuppression(unittest.TestCase):
    # Libellés de l'écran Profil et de la confirmation de suppression de l'app (dépôt privé).
    LIBELLES = {
        "fr": ("Profil", "Supprimer mon compte", "SUPPRIMER", "Supprimer définitivement"),
        "en": ("Profile", "Delete my account", "DELETE", "Delete permanently"),
        "es": ("Perfil", "Eliminar mi cuenta", "ELIMINAR", "Eliminar definitivamente"),
    }
    SANS_APP = {
        "fr": ("adresse e-mail de ton compte", "dans un nouveau message",
               "n'est supprimé qu'après ta réponse", "sous un mois"),
        "en": ("email address of your account", "in a new message",
               "only deleted after your reply", "within one month"),
        "es": ("dirección de correo electrónico de tu cuenta", "en un mensaje nuevo",
               "solo se elimina después de tu respuesta", "en el plazo de un mes"),
    }
    # Les puces de « Ce qui est supprimé », en entier ; celle du suivi est la phrase de la politique.
    DONNEES = {
        "fr": ("Ton compte : ton adresse e-mail, ton mot de passe, la langue de l'application au moment de "
               "l'inscription, et ton prénom si tu l'as indiqué.",
               "Ton suivi : les œuvres de ta bibliothèque et leur statut, les épisodes marqués comme vus, "
               "tes notes par épisode et par œuvre.",
               "Ton accord aux conditions : la version des conditions d'utilisation et de la politique de "
               "confidentialité que tu as acceptée, avec la date.",
               "Les journaux techniques liés à ton compte.",
               "Tes sessions de connexion (adresse IP et type d'appareil) et les compteurs d'utilisation liés "
               "à ton compte."),
        "en": ("Your account: your email address, your password, the app language when you signed up, and "
               "your first name if you added it.",
               "Your tracking: the shows in your library and their status, the episodes marked as watched, "
               "your ratings per episode and per show.",
               "Your agreement to the terms: the version of the terms of use and of the privacy policy that "
               "you accepted, with the date.",
               "The technical logs linked to your account.",
               "Your sign-in sessions (IP address and device type) and the usage counters linked to your "
               "account."),
        "es": ("Tu cuenta: tu dirección de correo electrónico, tu contraseña, el idioma de la aplicación en el "
               "momento del registro y tu nombre si lo indicaste.",
               "Tu seguimiento: las obras de tu biblioteca y su estado, los episodios marcados como vistos, "
               "tus notas por episodio y por obra.",
               "Tu aceptación de las condiciones: la versión de las condiciones de uso y de la política de "
               "privacidad que aceptaste, con la fecha.",
               "Los registros técnicos vinculados a tu cuenta.",
               "Tus sesiones (dirección IP y tipo de dispositivo) y los contadores de uso vinculados a tu "
               "cuenta."),
    }
    # Carte 477 : effacement immédiat de la base, sauvegardes sous 30 jours (écran 10 de l'app inchangé) ;
    # la même phrase dans la politique et dans la page de suppression.
    DELAI = {
        "fr": "effacées immédiatement de la base ; une copie dans une sauvegarde disparaît sous 30 jours",
        "en": "erased immediately from the database; a copy in a backup disappears within 30 days",
        "es": "se borran de inmediato de la base de datos; una copia que quede en un respaldo desaparece en "
              "un plazo de 30 días",
    }
    # Journaux, sessions et compteurs partent avec le compte (cascade) ; restent les journaux de Supabase
    # (28 jours au plus selon l'offre) et les e-mails gardés par Resend (30 jours).
    AVEC_LE_COMPTE = {
        "fr": ("Les journaux techniques, tes sessions de connexion et les compteurs d'utilisation liés à ton "
               "compte partent avec lui.",
               "Deux traces restent un temps chez nos prestataires : le journal des connexions de Supabase, "
               "au plus 28 jours, et les e-mails que Resend t'a envoyés, 30 jours.",
               "Restent tes préférences d'affichage, les affiches déjà affichées et, si tu en as fait un, le "
               "dernier export de tes données"),
        "en": ("The technical logs, your sign-in sessions and the usage counters linked to your account go "
               "with it.",
               "Two traces stay for a while with our providers: Supabase's log of sign-ins, for 28 days at "
               "most, and the emails Resend sent you, for 30 days.",
               "Your display preferences remain, as do the posters already shown and the last export of your "
               "data if you made one"),
        "es": ("Los registros técnicos, tus sesiones y los contadores de uso vinculados a tu cuenta se van "
               "con ella.",
               "Dos rastros quedan un tiempo en nuestros proveedores: el registro de inicios de sesión de "
               "Supabase, 28 días como máximo, y los correos que Resend te envió, 30 días.",
               "Quedan tus preferencias de visualización, los pósteres ya mostrados y, si hiciste una, la "
               "última exportación de tus datos"),
    }

    def test_suppression_libelles_app(self):  # RG4
        for langue, (profil, entree, mot, bouton) in self.LIBELLES.items():
            with self.subTest(langue=langue):
                texte = page("delete-account", langue).texte
                self.assertIn(f"{profil}, {entree}", texte)
                self.assertIn(mot, texte)
                self.assertIn(bouton, texte)

    def test_suppression_demande_sans_app(self):  # RG5
        for langue, phrases in self.SANS_APP.items():
            with self.subTest(langue=langue):
                p = page("delete-account", langue)
                self.assertIn("mailto:contact@tvtimi.fr", p.liens)
                for phrase in phrases:
                    self.assertIn(phrase, p.texte)

    def test_suppression_donnees(self):  # RG6
        for langue, puces in self.DONNEES.items():
            with self.subTest(langue=langue):
                texte = page("delete-account", langue).texte
                for puce in puces:
                    self.assertIn(puce, texte)
                self.assertIn(puces[1], page("privacy", langue).texte)

    def test_suppression_delai(self):  # RG7 ; carte 477, RG4
        for langue, formule in self.DELAI.items():
            with self.subTest(langue=langue):
                texte = page("delete-account", langue).texte
                self.assertIn(formule, texte)
                self.assertIn(formule, page("privacy", langue).texte)
                for phrase in self.AVEC_LE_COMPTE[langue]:
                    self.assertIn(phrase, texte)
                self.assertNotIn("90", texte)
                for ancienne in ("immédiatement et définitivement", "immediately and permanently",
                                 "de inmediato y de forma definitiva"):
                    self.assertNotIn(ancienne, texte)
                    self.assertNotIn(ancienne, page("privacy", langue).texte)


class TestVersion(unittest.TestCase):
    """Carte 477, RG6 : une version commune aux six textes, lisible par socle:verif-deploiement."""
    LIGNE = {"fr": "Version du {}.", "en": "Version of {}.", "es": "Versión del {}."}

    def test_meme_version_dans_les_six_textes(self):
        dates = set()
        for sorte in VERSIONNES:
            for langue in LANGUES:
                with self.subTest(sorte=sorte, langue=langue):
                    p = page(sorte, langue)
                    self.assertEqual(len(p.versions), 1, p.versions)
                    iso, texte = p.versions[0]
                    date.fromisoformat(iso)
                    self.assertRegex(iso, r"^\d{4}-\d{2}-\d{2}$")
                    self.assertEqual(texte, date_en_lettres(iso, langue))
                    self.assertIn(self.LIGNE[langue].format(texte), p.texte)
                    dates.add(iso)
        self.assertEqual(len(dates), 1, dates)

    def test_version_seulement_dans_les_textes_versionnes(self):
        for sorte in CHEMINS:
            if sorte in VERSIONNES:
                continue
            for langue in LANGUES:
                with self.subTest(sorte=sorte, langue=langue):
                    p = page(sorte, langue)
                    self.assertEqual(p.versions, [])
                    self.assertNotIn("{version}", p.brut)


class TestPolitique(unittest.TestCase):
    """Carte 477, RG1 : responsable, empreinte, TMDB, stockages de l'appareil, compteurs, Supabase Auth,
    plantages, autorité du pays."""
    ATTENDUS = {
        "fr": ("P.Dev", "empreinte", "image.tmdb.org", "adresse IP de ton téléphone", "base locale",
               "stockage sécurisé du système", "cache d'images", "compteurs d'utilisation",
               "effacés sous deux jours", "en cache 36 heures au plus", "journal des connexions", "Apple ou Google",
               "ou auprès de l'autorité du pays où tu vis", "au plus 28 jours",
               "et avec ton compte s'il est supprimé avant", "Elles restent après la déconnexion",
               "Le dernier export de tes données"),
        "en": ("P.Dev", "hash", "image.tmdb.org", "IP address of your phone", "local database",
               "system's secure storage", "image cache", "usage counters", "erased within two days", "for 36 hours at most",
               "log of sign-ins", "Apple or Google", "or with the authority of the country where you live",
               "28 days at most", "and with your account if it is deleted before",
               "They stay after you sign out", "The last export of your data"),
        "es": ("P.Dev", "huella", "image.tmdb.org", "dirección IP de tu teléfono", "base de datos local",
               "almacenamiento seguro del sistema", "caché de imágenes", "contadores de uso",
               "se borran en un plazo de dos días", "en caché 36 horas como máximo",
               "registro de inicios de sesión", "Apple o Google",
               "o ante la autoridad del país donde vives", "28 días como máximo",
               "y con tu cuenta si se elimina antes", "Se mantienen después de cerrar sesión",
               "La última exportación de tus datos"),
    }
    # Défauts relevés par les audits (carte 312) ; Sentry reste hors de la politique (carte 475).
    INTERDITS = {
        "fr": ("sous forme chiffrée", "sans jamais lui transmettre", "sociétés sont américaines", "Sentry"),
        "en": ("encrypted form", "without ever sending it", "companies are American", "Sentry"),
        "es": ("la guarda cifrada", "sin transmitirle nunca", "empresas son estadounidenses", "Sentry"),
    }

    def test_politique_contenu(self):
        for langue in LANGUES:
            with self.subTest(langue=langue):
                p = page("privacy", langue)
                for attendu in self.ATTENDUS[langue] + ("Supabase Pte. Ltd.",):
                    self.assertIn(attendu, p.texte)
                for interdit in self.INTERDITS[langue]:
                    self.assertNotIn(interdit, p.texte)
                # L'en-tête et le pied de page n'ont pas de lien mailto : celui-ci vient du texte.
                self.assertIn("mailto:contact@tvtimi.fr", p.liens)

    def test_responsable_renvoie_aux_mentions_legales(self):
        # Liens du texte seul : le pied de page lie déjà les mentions légales sur chaque page.
        for langue in LANGUES:
            with self.subTest(langue=langue):
                self.assertIn(CHEMINS["legal-notice"][langue], page("privacy", langue).liens_corps)


class TestServicesTiers(unittest.TestCase):
    """Carte 477, RG2 : un tableau des services qui reçoivent des données (Sentry exclu, carte 475)."""
    SERVICES = ("Supabase", "Resend", "TMDB", "GitHub")
    COLONNES = {
        "fr": ["Service", "Données reçues", "Localisation", "Contrat",
               "Transfert hors de l'Union européenne"],
        "en": ["Service", "Data received", "Location", "Contract", "Transfer outside the European Union"],
        "es": ["Servicio", "Datos recibidos", "Ubicación", "Contrato",
               "Transferencia fuera de la Unión Europea"],
    }

    def test_tableau_des_services(self):
        for langue in LANGUES:
            with self.subTest(langue=langue):
                tableaux = page("privacy", langue).tableaux
                self.assertEqual(len(tableaux), 1)
                region, (entete, *lignes) = tableaux[0]["region"], tableaux[0]["lignes"]
                self.assertEqual(region.get("role"), "region")
                self.assertEqual(region.get("tabindex"), "0")
                self.assertTrue(region.get("aria-label"))
                self.assertEqual([(t, s) for t, s, _ in entete], [("th", "col")] * 5)
                self.assertEqual([texte for _, _, texte in entete], self.COLONNES[langue])
                self.assertEqual(len(lignes), len(self.SERVICES))
                for ligne, service in zip(lignes, self.SERVICES):
                    self.assertEqual(len(ligne), 5)
                    self.assertEqual(ligne[0][:2], ("th", "row"))
                    self.assertTrue(ligne[0][2].startswith(service), ligne[0][2])
                    self.assertTrue(all(texte for _, _, texte in ligne), ligne)


class TestCGU(unittest.TestCase):
    """Carte 477, RG3 : éditeur nommé, mentions légales par lien, plus de médiateur (éditeur non
    professionnel, article L612-1 du code de la consommation)."""
    TRIBUNAUX = {
        "fr": "À défaut d'accord, le litige relève des tribunaux compétents.",
        "en": "Failing agreement, the dispute falls under the competent courts.",
        "es": "A falta de acuerdo, el litigio corresponde a los tribunales competentes.",
    }

    def test_cgu(self):
        for langue in LANGUES:
            with self.subTest(langue=langue):
                p = page("terms", langue)
                self.assertIn("par P.Dev" if langue == "fr" else "by P.Dev" if langue == "en"
                              else "por P.Dev", p.texte)
                self.assertIn(CHEMINS["legal-notice"][langue], p.liens_corps)
                self.assertIn(self.TRIBUNAUX[langue], p.texte)
                self.assertNotRegex(p.texte.lower(), r"\bm[ée]dia(?:teur|tor|dor)")
                self.assertNotIn("Dublin", p.texte)


class TestVersionFrancaise(unittest.TestCase):
    """Carte 477, RG5 : trois langues publiées, la version française fait foi."""
    FOI = {"en": "the French version prevails", "es": "prevalece la versión francesa"}

    def test_version_francaise_fait_foi(self):
        for sorte in VERSIONNES:
            self.assertNotIn("fait foi", page(sorte, "fr").texte)
            for langue, phrase in self.FOI.items():
                with self.subTest(sorte=sorte, langue=langue):
                    p = page(sorte, langue)
                    self.assertIn(phrase, p.texte)
                    self.assertIn(CHEMINS[sorte]["fr"], p.liens_corps)


class TestContact(unittest.TestCase):
    def test_contact_mailto(self):  # RG9
        for langue in LANGUES:
            with self.subTest(langue=langue):
                p = page("contact", langue)
                self.assertIn("mailto:contact@tvtimi.fr", p.liens)
                self.assertIn("contact@tvtimi.fr", p.texte)


if __name__ == "__main__":
    unittest.main()
