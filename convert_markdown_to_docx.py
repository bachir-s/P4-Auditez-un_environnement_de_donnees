#!/usr/bin/env python3
"""
Script pour convertir Rapport_Audit_SuperSmartMarket.md en .docx
en utilisant la structure et mise en forme de Rapport+d'audit.docx
"""

import shutil
import re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Chemins des fichiers
TEMPLATE_DOCX = "Rapport+d'audit.docx"
OUTPUT_DOCX = "Audit_SuperSmartMarket.docx"
MARKDOWN_FILE = "Rapport_Audit_SuperSmartMarket.md"

print("🔄 Conversion Markdown → DOCX")
print("="*60)

# Étape 1 : Dupliquer le fichier modèle
print(f"1️⃣  Duplication de {TEMPLATE_DOCX}...")
shutil.copy2(TEMPLATE_DOCX, OUTPUT_DOCX)
print(f"   ✅ Créé : {OUTPUT_DOCX}")

# Étape 2 : Lire le fichier Markdown
print(f"\n2️⃣  Lecture de {MARKDOWN_FILE}...")
with open(MARKDOWN_FILE, 'r', encoding='utf-8') as f:
    markdown_content = f.read()
print(f"   ✅ {len(markdown_content)} caractères lus")

# Étape 3 : Ouvrir le document Word
print(f"\n3️⃣  Ouverture de {OUTPUT_DOCX}...")
doc = Document(OUTPUT_DOCX)
print(f"   ✅ Document ouvert ({len(doc.paragraphs)} paragraphes existants)")

# Étape 4 : Supprimer le contenu existant (sauf en-tête/pied de page)
print(f"\n4️⃣  Suppression du contenu existant...")
# Garder les 5 premiers paragraphes (en-tête du rapport)
paragraphs_to_keep = 5
for _ in range(len(doc.paragraphs) - paragraphs_to_keep):
    doc.paragraphs[paragraphs_to_keep]._element.getparent().remove(doc.paragraphs[paragraphs_to_keep]._element)
print(f"   ✅ Contenu nettoyé")

# Étape 5 : Parser le Markdown et ajouter au document
print(f"\n5️⃣  Conversion Markdown → DOCX...")

def add_heading(doc, text, level):
    """Ajoute un titre avec le bon niveau"""
    paragraph = doc.add_heading(text, level=level)
    return paragraph

def add_paragraph(doc, text, style=None):
    """Ajoute un paragraphe"""
    if not text.strip():
        return doc.add_paragraph()

    paragraph = doc.add_paragraph(text, style=style)
    return paragraph

def add_table_from_markdown(doc, table_lines):
    """Crée un tableau à partir des lignes Markdown"""
    # Extraire les cellules
    rows = []
    for line in table_lines:
        if '|' in line and not line.strip().startswith('|---'):
            cells = [cell.strip() for cell in line.split('|')[1:-1]]
            if cells:
                rows.append(cells)

    if not rows:
        return

    # Créer le tableau
    table = doc.add_table(rows=len(rows), cols=len(rows[0]))
    table.style = 'Light Grid Accent 1'

    # Remplir le tableau
    for i, row_data in enumerate(rows):
        for j, cell_text in enumerate(row_data):
            cell = table.rows[i].cells[j]
            cell.text = cell_text
            # Mettre en gras la première ligne (en-têtes)
            if i == 0:
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        run.bold = True

def add_code_block(doc, code_lines):
    """Ajoute un bloc de code"""
    code_text = '\n'.join(code_lines)
    paragraph = doc.add_paragraph(code_text)
    paragraph.style = 'No Spacing'

    # Appliquer un style "code"
    for run in paragraph.runs:
        run.font.name = 'Courier New'
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0, 0, 0)

# Parser le Markdown ligne par ligne
lines = markdown_content.split('\n')
i = 0
in_code_block = False
code_lines = []
in_table = False
table_lines = []

while i < len(lines):
    line = lines[i]

    # Bloc de code
    if line.startswith('```'):
        if not in_code_block:
            in_code_block = True
            code_lines = []
        else:
            in_code_block = False
            add_code_block(doc, code_lines)
            code_lines = []
        i += 1
        continue

    if in_code_block:
        code_lines.append(line)
        i += 1
        continue

    # Tableau
    if '|' in line and line.strip().startswith('|'):
        if not in_table:
            in_table = True
            table_lines = []
        table_lines.append(line)
        i += 1
        continue
    elif in_table and not ('|' in line):
        # Fin du tableau
        in_table = False
        add_table_from_markdown(doc, table_lines)
        table_lines = []
        continue

    # Titres
    if line.startswith('# ') and not line.startswith('## '):
        add_heading(doc, line[2:].strip(), level=1)
    elif line.startswith('## ') and not line.startswith('### '):
        add_heading(doc, line[3:].strip(), level=2)
    elif line.startswith('### ') and not line.startswith('#### '):
        add_heading(doc, line[4:].strip(), level=3)
    elif line.startswith('#### '):
        add_heading(doc, line[5:].strip(), level=4)

    # Ligne de séparation
    elif line.strip() == '---':
        doc.add_page_break()

    # Liste à puces
    elif line.startswith('- ') or line.startswith('* '):
        text = line[2:].strip()
        paragraph = add_paragraph(doc, text, style='List Bullet')

    # Liste numérotée
    elif re.match(r'^\d+\.\s', line):
        text = re.sub(r'^\d+\.\s', '', line).strip()
        paragraph = add_paragraph(doc, text, style='List Number')

    # Paragraphe normal
    elif line.strip():
        # Remplacer les éléments Markdown inline
        text = line
        # Gras **texte**
        text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
        # Italique *texte*
        text = re.sub(r'\*(.+?)\*', r'\1', text)
        # Code inline `code`
        text = re.sub(r'`(.+?)`', r'\1', text)

        add_paragraph(doc, text)

    # Ligne vide
    else:
        doc.add_paragraph()

    i += 1

# Traiter les derniers éléments si nécessaire
if in_table:
    add_table_from_markdown(doc, table_lines)

print(f"   ✅ Conversion terminée")

# Étape 6 : Sauvegarder le document
print(f"\n6️⃣  Sauvegarde de {OUTPUT_DOCX}...")
doc.save(OUTPUT_DOCX)
print(f"   ✅ Document sauvegardé")

print("\n" + "="*60)
print(f"✅ SUCCÈS : {OUTPUT_DOCX} créé avec succès !")
print(f"📄 Contenu de {MARKDOWN_FILE} converti")
print(f"🎨 Mise en forme basée sur {TEMPLATE_DOCX}")
print("="*60)
