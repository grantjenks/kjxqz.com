"""Sphinx configuration for the KJXQZ documentation."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import kjxqz  # noqa: E402

project = 'KJXQZ'
copyright = kjxqz.__copyright__
author = kjxqz.__author__
version = release = kjxqz.__version__

exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']
master_doc = 'index'
html_baseurl = 'https://grantjenks.com/docs/kjxqz/'
html_theme = 'gjtheme'
html_theme_options = {'project_docs': True}
html_sidebars = {}
html_static_path = ['_static']
html_css_files = ['guide.css']
html_title = f'{project} {release}'
html_favicon = '_static/gj-logo.png'
html_domain_indices = False
html_show_sourcelink = False

# -- Options for HTMLHelp output ---------------------------------------------

# Output file base name for HTML help builder.
htmlhelp_basename = 'KJXQZDoc'


# -- Options for LaTeX output ------------------------------------------------

latex_elements = {
    # The paper size ('letterpaper' or 'a4paper').
    #
    # 'papersize': 'letterpaper',
    # The font size ('10pt', '11pt' or '12pt').
    #
    # 'pointsize': '10pt',
    # Additional stuff for the LaTeX preamble.
    #
    # 'preamble': '',
    # Latex figure (float) alignment
    #
    # 'figure_align': 'htbp',
}

# Grouping the document tree into LaTeX files. List of tuples
# (source start file, target name, title,
#  author, documentclass [howto, manual, or own class]).
latex_documents = [
    (master_doc, 'KJXQZ.tex', 'KJXQZ Documentation', 'Grant Jenks', 'manual'),
]


# -- Options for manual page output ------------------------------------------

# One entry per manual page. List of tuples
# (source start file, name, description, authors, manual section).
man_pages = [(master_doc, 'kjxqz', 'KJXQZ Documentation', [author], 1)]


# -- Options for Texinfo output ----------------------------------------------

# Grouping the document tree into Texinfo files. List of tuples
# (source start file, target name, title, author,
#  dir menu entry, description, category)
texinfo_documents = [
    (
        master_doc,
        'KJXQZ',
        'KJXQZ Documentation',
        author,
        'KJXQZ',
        'Fast anagram word solver tools.',
        'Miscellaneous',
    ),
]
