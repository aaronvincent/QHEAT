# Configuration file for the Sphinx documentation builder.

# -- Project information

project = 'QHEAT Docs'
copyright = '2024, QHEAT Group'
author = 'Aaron Vincent'

release = '0.1'
version = '0.1.0'

# -- General configuration

extensions = [
    'sphinx.ext.duration',
    'sphinx.ext.doctest',
    'sphinx.ext.autodoc',
    'sphinx.ext.autosummary',
    'sphinx.ext.intersphinx',
    'sphinx.ext.mathjax',
    'sphinx_copybutton',
    'sphinx_design',
    'sphinx_togglebutton',
]

intersphinx_mapping = {
    'python': ('https://docs.python.org/3/', None),
    'sphinx': ('https://www.sphinx-doc.org/en/master/', None),
}
intersphinx_disabled_domains = ['std']

templates_path = ['_templates']

# -- Options for HTML output

html_theme = 'furo'
html_title = 'QHEAT'
html_static_path = ['_static']
html_css_files = ['custom.css']
# Copied verbatim to the build root (standalone pages, not linked from the docs).
html_extra_path = ['_extra']
html_logo = '_static/qheat-logo.png'
# Cropped from the "Q" of the logo; regenerate with the snippet in the README.
html_favicon = '_static/favicon.png'

# Available to the templates in _templates/ (see the footer override).
html_context = {
    'logo_credit': 'Zac Picker',
}

# Queen's tricolour: blue, gold, red.
_queens_blue = '#11335D'
_queens_gold = '#C68B00'
_queens_red = '#B90E31'

_font_stack = 'Charter, "Bitstream Charter", "Sitka Text", Cambria, Georgia, serif'
_font_stack_headings = (
    '-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'
)

html_theme_options = {
    'light_css_variables': {
        'color-brand-primary': _queens_blue,
        'color-brand-content': _queens_blue,
        'color-brand-visited': _queens_red,
        'font-stack': _font_stack,
        'font-stack--headings': _font_stack_headings,
    },
    'dark_css_variables': {
        # The dark blue is unreadable on a dark background, so lean on the gold.
        'color-brand-primary': '#F0C24B',
        'color-brand-content': '#F0C24B',
        'color-brand-visited': '#E8817F',
        'font-stack': _font_stack,
        'font-stack--headings': _font_stack_headings,
    },
    # "Edit this page" links, so group members can contribute from the browser.
    'source_repository': 'https://github.com/aaronvincent/QHEAT/',
    'source_branch': 'main',
    'source_directory': 'docs/source/',
    'footer_icons': [
        {
            'name': 'GitHub',
            'url': 'https://github.com/aaronvincent/QHEAT',
            'html': """
                <svg stroke="currentColor" fill="currentColor" stroke-width="0" viewBox="0 0 16 16">
                    <path fill-rule="evenodd" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.012 8.012 0 0 0 16 8c0-4.42-3.58-8-8-8z"></path>
                </svg>
            """,
            'class': '',
        },
    ],
}

# -- Options for the copy button

# Don't copy prompt characters or output lines along with the command.
copybutton_prompt_text = r'>>> |\.\.\. |\$ '
copybutton_prompt_is_regexp = True

# -- Options for link checking (`make linkcheck`)

linkcheck_ignore = [
    # Requires a login, so it always reports as unauthorised.
    r'https://www\.benty-fields\.com/manage_jc',
    # These are all live in a browser but return 403 to automated requests.
    r'https://info\.cac\.queensu\.ca/',
    r'https://www\.queensu\.ca/physics/quarg/',
    r'https://klatexformula\.sourceforge\.io',
    # Serves an expired TLS certificate; the site itself is fine.
    r'https://loopedia\.mpp\.mpg\.de/',
]
linkcheck_timeout = 20

# -- Options for EPUB output
epub_show_urls = 'footnote'

# -- Options for LaTeX compilation
latex_engine = "xelatex"
