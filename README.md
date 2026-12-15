# The Maedeup Studio

Site vitrine d'un studio **fictif** de films et portraits de mariage cinématographiques, entre Séoul et Paris.
Projet personnel · identité & site : [Design by Stelva](https://designbystelva.com).

- 6 pages en trois langues : français (`*.html`), coréen (`*.ko.html`), anglais (`*.en.html`)
- HTML / CSS / JS statiques, sans dépendance
- « Moving portraits » : les vignettes rejouent un extrait du film au survol

## Modifier le site

Les pages sont générées par `_build.py` (en-tête, pied de page, contenu) :

```bash
python3 _build.py
```

Les traductions sont dans `_i18n_table.py` (texte français → anglais, coréen).

Chiffres, avis, équipe et disponibilités sont des exemples.
