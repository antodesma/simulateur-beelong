"""
Module "Note Beelong" - veille marchés et produits.
Beelong Family Office - projet de stage

IMPORTANT : ce module ne fait AUCUN appel réseau automatique. Il fige un
instantané de données de marché et de seuils réglementaires, vérifiés
manuellement et sourcés, à une date donnée (DATE_MISE_A_JOUR). Il doit être
rafraîchi à la main avant chaque utilisation - voir la checklist à la fin
de ce fichier. Présenter une donnée de marché vieille de plusieurs semaines
comme "à jour" serait trompeur ; la date de mise à jour est donc affichée
bien en évidence partout où ces chiffres sont montrés.

Ce module n'émet aucune recommandation d'investissement : il rassemble des
indicateurs de marché publics et des seuils réglementaires, organisés
autour des deux pôles affichés par Beelong Family Office sur son site
(beelongfamily.com) — ingénierie patrimoniale (stratégie juridique et
fiscale) et investissement (toutes classes d'actifs) — pour que la veille
parle directement le langage de leurs métiers plutôt que d'être un digest
macro générique.
"""

from dataclasses import dataclass, field


DATE_MISE_A_JOUR = "26 novembre 2026"


@dataclass
class Indicateur:
    libelle: str
    valeur: str
    date_donnee: str
    source: str
    commentaire: str = ""
    lecture: str = ""  # "pourquoi ça compte" - l'usage concret en rendez-vous, jamais un conseil en investissement
    fiable: bool = True  # False si les sources divergent significativement


@dataclass
class SectionVeille:
    titre: str
    axe_beelong: str  # le pôle Beelong correspondant, pour ancrer la veille à leur métier
    indicateurs: list = field(default_factory=list)
    note_methodo: str = ""


# --- 1. Marchés financiers & taux --------------------------------------
# Rattaché au pôle "Investissement" : ces indicateurs conditionnent
# directement l'univers d'investissement toutes classes d'actifs.
SECTION_MARCHES = SectionVeille(
    titre="Marchés financiers & taux",
    axe_beelong="Investissement",
    indicateurs=[
        Indicateur(
            libelle="CAC 40",
            valeur="8 369 points à la clôture du 13 novembre 2026 (+2,8 % sur la semaine, en hausse chaque séance)",
            date_donnee="13 novembre 2026",
            source="Boursedirect - bilan hebdomadaire",
            commentaire="TotalEnergies en tête (pétrole au-dessus de 96 $), luxe en retrait (Kering) après des résultats Richemont mal accueillis.",
            lecture=(
                "Sert à répondre calmement à un client qui s'inquiète ou s'enthousiasme sur ses lignes "
                "actions ; une semaine positive n'est ni un signal d'achat ni un signal de vente en soi."
            ),
            fiable=False,
        ),
        Indicateur(
            libelle="OAT France 10 ans",
            valeur="≈ 4,9 % - 5,0 %",
            date_donnee="20 octobre 2026",
            source="TradingEconomics / presse financière - les sources divergent sur la 2e décimale",
            commentaire=(
                "En nette hausse par rapport au début d'année 2026 (environ 3,6 % en janvier). "
                "Pertinent pour la tarification des produits structurés et l'arbitrage fonds euros / obligataire direct."
            ),
            lecture=(
                "Utile pour expliquer pourquoi les nouveaux produits structurés affichent des taux garantis "
                "plus attractifs qu'il y a un an."
            ),
            fiable=False,
        ),
        Indicateur(
            libelle="Taux de dépôt BCE",
            valeur="2,50 % (statu quo confirmé)",
            date_donnee="décision du 10 septembre 2026 (effective au 16 septembre), confirmée par le statu quo du 29 octobre 2026 ; prochaine réunion mi-décembre 2026",
            source="Banque de France ; BCE (communiqué du 29 octobre 2026)",
            lecture="Point de repère pour toute discussion sur le coût du crédit (immobilier, avance sur titres) avec un client.",
        ),
        Indicateur(
            libelle="Fourchette cible Fed Funds (Réserve fédérale US)",
            valeur="3,75 % - 4,00 %",
            date_donnee="décision FOMC des 15-16 septembre 2026 (+25 pb)",
            source="Presse financière spécialisée (boursenews.ma), à recouper avec le communiqué officiel du FOMC",
            lecture="Pertinent pour un client exposé aux marchés américains ou au dollar dans son allocation.",
        ),
    ],
    note_methodo=(
        "Les niveaux de marché (actions, taux) bougent en continu : à rafraîchir le jour-même de toute "
        "utilisation face à un client ou à l'équipe, jamais présenté au-delà de quelques jours sans revérification."
    ),
)

# --- 1bis. Family offices : tendances du secteur -------------------------
# Ajouté suite à une remarque d'Antonin : la note restait trop "marchés
# génériques" et pas assez ancrée dans le monde des family offices dans
# lequel évolue Beelong. Données du Baromètre EY/AFFO, référence du secteur.
SECTION_FAMILY_OFFICE = SectionVeille(
    titre="Family offices : tendances du secteur",
    axe_beelong="Culture family office",
    indicateurs=[
        Indicateur(
            libelle="Allocation d'actifs moyenne des family offices français",
            valeur="Actions 57 % (dont private equity 34 %, actions cotées 23 %), immobilier 16 %, obligataire 12 %, liquidités 8 %, alternatifs 7 %",
            date_donnee="enquête menée mars-mai 2026, 107 répondants représentant 928 familles",
            source="EY / AFFO - 11e Baromètre des Family Offices",
            commentaire="Le private equity recule de 3,5 points sur un an au profit des actions cotées (+5,7 pts).",
            lecture="Repère utile pour situer une allocation donnée face à la moyenne du secteur en rendez-vous.",
        ),
        Indicateur(
            libelle="Dynamique d'investissement sur 12 mois",
            valeur="36 % des family offices ont accru leurs investissements (-6 pts sur un an), 48 % les ont maintenus (+4 pts), 16 % les ont réduits",
            date_donnee="même enquête, 2026",
            source="EY / AFFO",
            lecture="Une prudence légèrement accrue par rapport à l'édition précédente, cohérente avec le contexte de taux et de fiscalité incertain.",
        ),
    ],
    note_methodo="Baromètre annuel (édition de juin 2026 pour les données 2025) : revérifier qu'aucune édition plus récente n'est sortie avant réutilisation après mi-2027.",
)

# --- 2. Immobilier patrimonial -------------------------------------------
SECTION_IMMOBILIER = SectionVeille(
    titre="Immobilier patrimonial",
    axe_beelong="Investissement",
    indicateurs=[
        Indicateur(
            libelle="Taux de distribution moyen des SCPI (TDVM), marché 2025",
            valeur="4,91 %",
            date_donnee="données annuelles 2025",
            source="ASPIM (Association française des Sociétés de Placement Immobilier)",
            commentaire=(
                "Moyenne de marché, tous secteurs confondus (bureaux, commerces, santé, logistique). "
                "Une SCPI donnée peut s'écarter sensiblement de cette moyenne, à la hausse comme à la "
                "baisse : ce chiffre sert de repère de marché, pas de performance d'un véhicule en particulier."
            ),
            lecture=(
                "Permet de resituer la performance d'une SCPI proposée face à la moyenne du marché, "
                "sans se prononcer sur un véhicule en particulier."
            ),
        ),
    ],
    note_methodo=(
        "Le TDVM 2025 est une donnée annuelle publiée en début d'année suivante : fiable jusqu'à la "
        "publication des chiffres 2026 (attendue vers février-mars 2027)."
    ),
)

# --- 3. Investissements non cotés ---------------------------------------
SECTION_NON_COTE = SectionVeille(
    titre="Investissements non cotés",
    axe_beelong="Investissement",
    indicateurs=[
        Indicateur(
            libelle="TRI net du capital-investissement français depuis l'origine",
            valeur="11,3 % par an",
            date_donnee="étude parue le 8 juillet 2025",
            source="France Invest / EY, étude annuelle de performance nette",
            lecture=(
                "Point de comparaison utile pour expliquer la logique de diversification vers le non coté, "
                "en rappelant systématiquement l'horizon de blocage (8-12 ans) et le risque de perte en capital."
            ),
        ),
        Indicateur(
            libelle="TRI net du capital-investissement français sur 10 ans",
            valeur="entre 12,4 % et 12,7 % selon les tableaux de l'étude (incohérence interne au document)",
            date_donnee="étude parue le 8 juillet 2025",
            source="France Invest / EY",
            commentaire=(
                "À comparer, dans la même étude, au CAC 40 (8,9 % sur 10 ans) et au CAC All Tradable "
                "(8,3 % sur 10 ans) : l'écart illustre la prime d'illiquidité mise en avant par la classe "
                "d'actifs, mais ne doit jamais être présenté sans rappeler l'horizon de blocage (8-12 ans) "
                "et le risque de perte en capital."
            ),
            lecture="Chiffre à manier avec précaution (incohérence interne à l'étude) ; illustre un écart de marché, pas une promesse de performance.",
            fiable=False,
        ),
    ],
    note_methodo=(
        "Étude annuelle (millésime 2025, publiée juillet 2025) : prochaine édition attendue mi-2026, "
        "à vérifier avant toute réutilisation après cette date."
    ),
)

# --- 4bis. Investissement à impact & finance durable ---------------------
# Ajouté pour refléter le vrai positionnement de Beelong Family Office :
# société à mission, filtre d'impact positif appliqué aux allocations - un
# axe absent de la note tant qu'elle ne couvrait que des classes d'actifs
# "classiques". Donnée de marché publique, pas une allocation Beelong.
SECTION_IMPACT = SectionVeille(
    titre="Investissement à impact & finance durable",
    axe_beelong="Investissement",
    indicateurs=[
        Indicateur(
            libelle="Encours de l'investissement responsable en France",
            valeur="2 971 Md€ (+4,8 % sur un an) - dont 2 850 Md€ Article 8 SFDR et 121 Md€ Article 9 (+10,5 % sur un an)",
            date_donnee="données 2025, publiées en 2026",
            source="AFG - Panorama de l'investissement responsable 2025",
            commentaire="73 % des encours proviennent d'investisseurs institutionnels, 27 % de clientèle privée.",
            lecture=(
                "Repère utile face à un client qui doute de la taille réelle du marché à impact - un sujet "
                "central pour une maison engagée comme société à mission et labellisée B Corp."
            ),
        ),
    ],
    note_methodo="Donnée annuelle (AFG) : revérifier qu'aucune publication plus récente n'est sortie avant réutilisation après le T1 2027.",
)

# --- 4. Épargne réglementée / assurance-vie ------------------------------
SECTION_EPARGNE = SectionVeille(
    titre="Assurance-vie & épargne",
    axe_beelong="Investissement",
    indicateurs=[
        Indicateur(
            libelle="Rendement moyen des fonds euros, marché 2025",
            valeur="2,60 % (France Assureurs) / 2,63 % (ACPR)",
            date_donnee="données annuelles 2025, publiées en 2026",
            source="France Assureurs ; ACPR",
            commentaire=(
                "Rendement moyen de marché, avant prélèvements sociaux et fiscalité. Un contrat donné "
                "(France ou Luxembourg) peut verser un rendement différent de cette moyenne."
            ),
            lecture="Point de départ pour toute conversation sur la part d'un contrat à garder en fonds euros plutôt qu'en unités de compte.",
        ),
    ],
    note_methodo="Donnée annuelle, stable jusqu'à la publication des chiffres 2026 (début 2027).",
)

# --- 5. Fiscalité & seuils réglementaires du dirigeant / transmission ----
# Pas des "marchés" au sens strict, mais tout aussi volatile pour un family
# office : plafonds, barèmes et dates-limites qui changent chaque année ou
# au gré des lois de finances. Repris ici depuis fiscalite.py/demembrement.py
# (déjà vérifiés et testés dans l'outil) pour que la note de veille serve
# aussi de pense-bête réglementaire, sans dupliquer une deuxième source de
# vérité : les seuils ci-dessous DOIVENT rester synchronisés avec les
# constantes des modules de simulation.
SECTION_FISCALITE = SectionVeille(
    titre="Seuils réglementaires - dirigeant, transmission",
    axe_beelong="Ingénierie patrimoniale",
    indicateurs=[
        Indicateur(
            libelle="PASS (plafond annuel de la sécurité sociale) 2026",
            valeur="48 060 € / an (4 005 € / mois)",
            date_donnee="exercice 2026",
            source="Sécurité sociale - arrêté annuel (repris dans fiscalite.py : PASS_2026)",
            lecture="Sert à recalculer rapidement un plafond de cotisation ou un seuil social pendant un rendez-vous.",
        ),
        Indicateur(
            libelle="Abattement forfaitaire 10 % frais professionnels",
            valeur="plancher 509 € - plafond 14 555 €",
            date_donnee="revenus 2025, déclaration 2026",
            source="Code général des impôts (repris dans fiscalite.py)",
            lecture="Rarement déterminant seul, mais utile pour vérifier une déclaration de revenus d'un dirigeant assimilé salarié.",
        ),
        Indicateur(
            libelle="Exonération régime mère-fille (remontée de dividendes en holding)",
            valeur="95 % (quote-part de frais et charges de 5 % réintégrée)",
            date_donnee="en vigueur",
            source="Code général des impôts",
            lecture="Argument clé pour expliquer l'intérêt d'une holding qui perçoit les dividendes de la société opérationnelle.",
        ),
        Indicateur(
            libelle="Pacte Dutreil - abattement transmission d'entreprise",
            valeur="75 % de la valeur transmise, sous engagement collectif puis individuel de conservation",
            date_donnee="en vigueur",
            source="Code général des impôts",
            lecture="À mentionner dès qu'un client évoque la transmission de son entreprise à ses enfants.",
        ),
        Indicateur(
            libelle="Apport-cession (article 150-0 B ter du CGI)",
            valeur="report d'imposition de la plus-value sous condition de réinvestissement de 60 % dans une activité économique sous 24 mois",
            date_donnee="en vigueur",
            source="Code général des impôts",
            lecture="Utile quand un client envisage de céder des titres après les avoir apportés à une holding.",
        ),
        Indicateur(
            libelle="Abattement donation en ligne directe (parent → enfant)",
            valeur="100 000 € par parent et par enfant, renouvelable tous les 15 ans",
            date_donnee="en vigueur",
            source="Code général des impôts (repris dans demembrement.py : ABATTEMENT_DONATION_LIGNE_DIRECTE)",
            lecture="Le chiffre le plus souvent cité en premier rendez-vous transmission.",
        ),
        Indicateur(
            libelle="Abattement donation grand-parent → petit-enfant",
            valeur="31 865 €, renouvelable tous les 15 ans",
            date_donnee="en vigueur",
            source="Code général des impôts",
            lecture="À mentionner quand un client veut aussi transmettre à ses petits-enfants, en plus de ses enfants.",
        ),
    ],
    note_methodo=(
        "Ces seuils changent typiquement une fois par an (loi de finances, votée en décembre). "
        "Point de vigilance : revérifier systématiquement à chaque nouvelle loi de finances, et à chaque "
        "fois que fiscalite.py ou demembrement.py sont mis à jour, pour que cette note reste synchronisée "
        "avec l'outil de simulation."
    ),
)

# --- 6. Positionnement Beelong Family Office -----------------------------
# Pas des indicateurs chiffrés : Beelong ne publie pas de liste nommée de
# partenaires/produits sur son site (contrairement à d'autres cabinets) -
# son positionnement public porte sur l'indépendance et l'engagement.
# Repris tel quel depuis beelongfamily.com, pour qu'Antonin puisse resituer
# immédiatement un élément entendu en entretien dans la bonne case.
POSITIONNEMENT_BEELONG = {
    "Indépendance": [
        "100 % des revenus proviennent d'honoraires",
        "Aucune rétrocession versée par les établissements financiers",
    ],
    "Deux pôles": [
        "Ingénierie patrimoniale (stratégie juridique et fiscale)",
        "Investissement (toutes classes d'actifs)",
    ],
    "Engagement": [
        "Société à mission depuis 2024",
        "Label B Corp obtenu en septembre 2025",
        "Membre de 1% for the Planet",
        "Au moins 1 % du chiffre d'affaires reversé à des organismes caritatifs",
    ],
    "Équipe": [
        "2 associées, 13 collaborateurs",
        "3 ingénieurs patrimoniaux, 6 spécialistes investissement, 2 middle-officers, 1 responsable administratif",
    ],
    "Distinctions": [
        "Mention spéciale Impact 2023 (Occur)",
        "Trophée du meilleur family office 2023 et 2024 (Occur, jury d'entrepreneurs), Coup de cœur 2025",
        "Trophée d'or 2025 du Sommet du Patrimoine et de la Performance (jury de professionnels)",
        "Classement \"Incontournable\" - Décideurs Patrimoine (Leaders League)",
    ],
}

TOUTES_SECTIONS = [
    SECTION_MARCHES,
    SECTION_FAMILY_OFFICE,
    SECTION_IMMOBILIER,
    SECTION_NON_COTE,
    SECTION_IMPACT,
    SECTION_EPARGNE,
    SECTION_FISCALITE,
]


# --- Checklist de rafraîchissement --------------------------------------
# À suivre AVANT toute utilisation de cette note devant un client ou l'équipe.
CHECKLIST_RAFRAICHISSEMENT = [
    "CAC 40 et taux (OAT, BCE, Fed) : revérifier le jour-même (source officielle : Banque de France, BCE, Fed).",
    "Fonds euros et SCPI (TDVM) : données annuelles - revérifier qu'aucune publication plus récente "
    "(France Assureurs, ACPR, ASPIM) n'est sortie entre-temps.",
    "Performance capital-investissement (France Invest/EY) : revérifier qu'aucune étude plus récente n'a été publiée.",
    "Seuils fiscaux (PASS, abattements, Dutreil, 150-0 B ter) : revérifier après chaque loi de finances "
    "(votée en général en décembre) et resynchroniser avec fiscalite.py / demembrement.py si un seuil change.",
    "Ne jamais présenter un chiffre marqué fiable=False sans le recouper avec une source officielle d'abord.",
    "Mettre à jour DATE_MISE_A_JOUR dans ce fichier à chaque rafraîchissement.",
]


if __name__ == "__main__":
    print(f"Note Beelong - instantané du {DATE_MISE_A_JOUR}\n")
    for section in TOUTES_SECTIONS:
        print(f"== {section.titre} ({section.axe_beelong}) ==")
        for ind in section.indicateurs:
            drapeau = " [À RECOUPER]" if not ind.fiable else ""
            print(f"- {ind.libelle} : {ind.valeur}{drapeau}")
            print(f"  source : {ind.source} ({ind.date_donnee})")
        print()
