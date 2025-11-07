#!/usr/bin/env python3
"""
Script pour formater correctement Audit_SuperSmartMarket.docx
en appliquant les styles Markdown (gras, italique, code, etc.)
"""

from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import re

DOCX_FILE = "Audit_SuperSmartMarket.docx"

print("🎨 Formatage du document Word")
print("="*60)

# Ouvrir le document
print(f"1️⃣  Ouverture de {DOCX_FILE}...")
doc = Document(DOCX_FILE)
print(f"   ✅ {len(doc.paragraphs)} paragraphes trouvés")

def apply_markdown_formatting(paragraph):
    """
    Applique la mise en forme Markdown dans un paragraphe Word
    """
    if not paragraph.text:
        return

    text = paragraph.text

    # Créer une liste de segments avec leur formatage
    segments = []

    # Pattern pour capturer **gras**, *italique*, `code`, etc.
    # On traite dans l'ordre : gras, italique, code

    # 1. Traiter **gras**
    parts = re.split(r'(\*\*.*?\*\*)', text)
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            # Texte en gras
            content = part[2:-2]
            segments.append({'text': content, 'bold': True, 'italic': False, 'code': False})
        else:
            # Continuer à traiter ce segment pour italique et code
            # 2. Traiter *italique* (mais pas **)
            sub_parts = re.split(r'(?<!\*)(\*[^\*]+?\*)(?!\*)', part)
            for sub_part in sub_parts:
                if sub_part.startswith('*') and sub_part.endswith('*') and not sub_part.startswith('**'):
                    # Texte en italique
                    content = sub_part[1:-1]
                    segments.append({'text': content, 'bold': False, 'italic': True, 'code': False})
                else:
                    # 3. Traiter `code`
                    code_parts = re.split(r'(`[^`]+?`)', sub_part)
                    for code_part in code_parts:
                        if code_part.startswith('`') and code_part.endswith('`'):
                            # Texte en code
                            content = code_part[1:-1]
                            segments.append({'text': content, 'bold': False, 'italic': False, 'code': True})
                        else:
                            # Texte normal
                            if code_part:
                                segments.append({'text': code_part, 'bold': False, 'italic': False, 'code': False})

    # Supprimer tous les runs existants
    for run in paragraph.runs:
        run.text = ''

    # Recréer les runs avec le bon formatage
    for segment in segments:
        if not segment['text']:
            continue

        run = paragraph.add_run(segment['text'])

        if segment['bold']:
            run.bold = True

        if segment['italic']:
            run.italic = True

        if segment['code']:
            run.font.name = 'Courier New'
            run.font.size = Pt(9)
            run.font.color.rgb = RGBColor(51, 51, 51)
            # Fond gris clair pour le code (approximation)
            run.font.highlight_color = None

def format_table_cells(table):
    """
    Applique le formatage Markdown dans les cellules du tableau
    """
    for row in table.rows:
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                apply_markdown_formatting(paragraph)

# Étape 2 : Parcourir tous les paragraphes
print(f"\n2️⃣  Application du formatage Markdown...")
formatted_count = 0

for i, paragraph in enumerate(doc.paragraphs):
    original_text = paragraph.text

    # Vérifier si le paragraphe contient des marqueurs Markdown
    if '**' in original_text or '`' in original_text or ('*' in original_text and '**' not in original_text):
        apply_markdown_formatting(paragraph)
        formatted_count += 1

        if formatted_count % 50 == 0:
            print(f"   📝 {formatted_count} paragraphes formatés...")

print(f"   ✅ {formatted_count} paragraphes formatés")

# Étape 3 : Parcourir tous les tableaux
print(f"\n3️⃣  Formatage des tableaux...")
table_count = 0
for table in doc.tables:
    format_table_cells(table)
    table_count += 1

print(f"   ✅ {table_count} tableaux formatés")

# Étape 4 : Traiter les emojis et symboles spéciaux
print(f"\n4️⃣  Optimisation des symboles...")

emoji_map = {
    '✅': '✅',
    '❌': '❌',
    '⚠️': '⚠️',
    '🔴': '🔴',
    '🟠': '🟠',
    '🟡': '🟡',
    '⚪': '⚪',
    '📊': '📊',
    '💰': '💰',
    '🎯': '🎯',
    '📈': '📈',
    '⏱️': '⏱️',
    '🔒': '🔒',
    '💡': '💡',
}

symbol_count = 0
for paragraph in doc.paragraphs:
    text = paragraph.text
    for emoji in emoji_map:
        if emoji in text:
            symbol_count += 1

print(f"   ✅ {symbol_count} symboles trouvés et préservés")

# Étape 5 : Sauvegarder
print(f"\n5️⃣  Sauvegarde de {DOCX_FILE}...")
doc.save(DOCX_FILE)
print(f"   ✅ Document sauvegardé")

print("\n" + "="*60)
print(f"✅ SUCCÈS : Formatage terminé !")
print(f"   • {formatted_count} paragraphes formatés")
print(f"   • {table_count} tableaux formatés")
print(f"   • Gras : **texte** → texte en gras")
print(f"   • Italique : *texte* → texte en italique")
print(f"   • Code : `code` → code formaté")
print("="*60)
