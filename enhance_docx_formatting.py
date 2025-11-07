#!/usr/bin/env python3
"""
Script pour améliorer davantage le formatage de Audit_SuperSmartMarket.docx
- Coloriser les titres importants
- Améliorer les tableaux
- Mettre en valeur les sections critiques
"""

from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

DOCX_FILE = "Audit_SuperSmartMarket.docx"

print("🎨 Amélioration du formatage Word")
print("="*60)

# Ouvrir le document
print(f"1️⃣  Ouverture de {DOCX_FILE}...")
doc = Document(DOCX_FILE)
print(f"   ✅ Document ouvert")

def set_cell_background(cell, fill_color):
    """Définit la couleur de fond d'une cellule"""
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), fill_color)
    cell._element.get_or_add_tcPr().append(shading_elm)

def colorize_heading(paragraph, color_rgb):
    """Colore un titre"""
    for run in paragraph.runs:
        run.font.color.rgb = RGBColor(*color_rgb)

def make_bold_if_keywords(paragraph, keywords):
    """Met en gras les mots-clés importants"""
    text = paragraph.text
    for keyword in keywords:
        if keyword.lower() in text.lower():
            for run in paragraph.runs:
                if keyword.lower() in run.text.lower():
                    run.bold = True

# Étape 2 : Améliorer les titres
print(f"\n2️⃣  Amélioration des titres...")

title_colors = {
    'RAPPORT D\'AUDIT': (0, 70, 127),      # Bleu foncé
    'CONTEXTE': (0, 112, 192),             # Bleu
    'RECOMMANDATIONS': (192, 0, 0),        # Rouge
    'CONCLUSION': (0, 112, 192),           # Bleu
    'Scénario B': (192, 0, 0),             # Rouge (important)
    'PRIORITAIRE': (192, 0, 0),            # Rouge
    'CRITIQUE': (192, 0, 0),               # Rouge
    'ACID': (0, 112, 192),                 # Bleu
}

heading_count = 0
for paragraph in doc.paragraphs:
    if paragraph.style.name.startswith('Heading'):
        # Mettre en gras tous les titres
        for run in paragraph.runs:
            run.bold = True

        # Coloriser certains titres importants
        for keyword, color in title_colors.items():
            if keyword in paragraph.text:
                colorize_heading(paragraph, color)
                heading_count += 1
                break

print(f"   ✅ {heading_count} titres colorisés")

# Étape 3 : Améliorer les tableaux
print(f"\n3️⃣  Amélioration des tableaux...")

table_improved = 0
for table in doc.tables:
    # Style de la première ligne (en-têtes)
    if len(table.rows) > 0:
        for cell in table.rows[0].cells:
            # Fond bleu pour les en-têtes
            set_cell_background(cell, 'D9E2F3')  # Bleu clair
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.bold = True
                    run.font.size = Pt(11)

    # Alterner les couleurs des lignes (zebra striping)
    for i, row in enumerate(table.rows):
        if i > 0 and i % 2 == 0:  # Lignes paires (sauf l'en-tête)
            for cell in row.cells:
                set_cell_background(cell, 'F2F2F2')  # Gris très clair

    table_improved += 1

print(f"   ✅ {table_improved} tableaux améliorés")

# Étape 4 : Mettre en valeur les éléments importants
print(f"\n4️⃣  Mise en valeur des éléments clés...")

# Mots-clés à mettre en gras
important_keywords = [
    'RECOMMANDATION PRIORITAIRE',
    'Scénario B',
    'ACID',
    'CRITICAL',
    'atomicité',
    'solution définitive',
    'impossible',
    '97,5%',
    '9 057,29€',
]

keywords_found = 0
for paragraph in doc.paragraphs:
    original_text = paragraph.text
    for keyword in important_keywords:
        if keyword in original_text:
            make_bold_if_keywords(paragraph, [keyword])
            keywords_found += 1

print(f"   ✅ {keywords_found} mots-clés mis en valeur")

# Étape 5 : Améliorer les listes à puces
print(f"\n5️⃣  Amélioration des listes...")

list_count = 0
for paragraph in doc.paragraphs:
    if paragraph.style.name in ['List Bullet', 'List Number']:
        # Ajouter un peu d'espacement
        paragraph.paragraph_format.space_before = Pt(3)
        paragraph.paragraph_format.space_after = Pt(3)

        # Si la puce commence par un emoji ou symbole spécial
        text = paragraph.text
        if text.startswith(('✅', '❌', '⚠️', '🔴', '🟠', '🟡', '⚪')):
            # Mettre en gras le premier run
            if paragraph.runs:
                paragraph.runs[0].bold = True

        list_count += 1

print(f"   ✅ {list_count} éléments de liste améliorés")

# Étape 6 : Améliorer les sections de code
print(f"\n6️⃣  Amélioration des blocs de code...")

code_blocks = 0
for paragraph in doc.paragraphs:
    # Détecter les blocs de code (style No Spacing avec Courier New)
    if paragraph.style.name == 'No Spacing':
        has_code_font = any(run.font.name == 'Courier New' for run in paragraph.runs)
        if has_code_font:
            # Ajouter un fond gris très clair
            # Note: python-docx ne supporte pas directement le shading de paragraphe
            # On modifie juste la police
            for run in paragraph.runs:
                run.font.name = 'Consolas'  # Police plus moderne
                run.font.size = Pt(9)
                run.font.color.rgb = RGBColor(0, 0, 128)  # Bleu foncé

            code_blocks += 1

print(f"   ✅ {code_blocks} blocs de code améliorés")

# Étape 7 : Sauvegarder
print(f"\n7️⃣  Sauvegarde finale de {DOCX_FILE}...")
doc.save(DOCX_FILE)
print(f"   ✅ Document sauvegardé")

print("\n" + "="*60)
print(f"✅ SUCCÈS : Formatage amélioré !")
print(f"")
print(f"📊 Résumé des améliorations :")
print(f"   • {heading_count} titres colorisés")
print(f"   • {table_improved} tableaux stylés (en-têtes + zebra)")
print(f"   • {keywords_found} mots-clés mis en valeur")
print(f"   • {list_count} listes améliorées")
print(f"   • {code_blocks} blocs de code formatés")
print("="*60)
