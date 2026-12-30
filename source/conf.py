# Configuration file for the Sphinx documentation builder.
# https://www.sphinx-doc.org/en/master/usage/configuration.html

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parents[1]
_SCRIPTS = _REPO_ROOT / "scripts"
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from language_switcher import switcher_hrefs  # noqa: E402

# -- Project information -----------------------------------------------------
project = 'FiveAges Sim'
copyright = '2024-2026, FiveAges'
author = 'FiveAges'

# -- General configuration ---------------------------------------------------
extensions = [
    'myst_parser',
    'sphinx_copybutton',
    'sphinxcontrib.mermaid',
]

templates_path = ['_templates']
# Vendored upstream README copies are included from other pages; they are
# not standalone Sphinx documents.
exclude_patterns = ['_vendored', '_vendored/**']

# Source file suffixes
source_suffix = {
    '.rst': 'restructuredtext',
    '.md': 'markdown',
}

# The master toctree document
master_doc = 'index'

# -- MyST configuration ------------------------------------------------------
myst_enable_extensions = [
    'colon_fence',
    'deflist',
    'fieldlist',
    'substitution',
    'tasklist',
]
myst_heading_anchors = 3

# -- Mermaid configuration ---------------------------------------------------
mermaid_version = "10.6.1"
mermaid_init_js = "mermaid.initialize({startOnLoad:true, theme:'default'});"

# -- Options for HTML output -------------------------------------------------
html_theme = 'furo'
html_title = 'FiveAges Sim Docs'
html_static_path = ['_static']

# Furo theme options
html_theme_options = {
    "source_repository": "https://github.com/fiveages-sim/docs",
    "source_branch": "main",
    "source_directory": "source/",
    "light_css_variables": {
        "color-brand-primary": "#2980b9",
        "color-brand-content": "#2980b9",
    },
    "sidebar_hide_name": False,
}

# Custom CSS
html_css_files = ['custom.css']

# Custom sidebar templates (UniLab order: brand, language dropdown, search, nav)
html_sidebars = {
    "**": [
        "sidebar/brand.html",
        "sidebar/lang_switcher.html",
        "sidebar/search.html",
        "sidebar/scroll-start.html",
        "sidebar/navigation.html",
        "sidebar/scroll-end.html",
    ],
}

# -- Internationalization ----------------------------------------------------
language = 'en'
locale_dirs = ['../locale/']
gettext_compact = False
gettext_uuid = True
gettext_additional_targets = ['literal-block', 'raw']

# -- Language switcher for Furo ----------------------------------------------
# GitHub Pages project site is served at /docs/, not the domain root.
# The sidebar dropdown uses *relative* counterpart hrefs so that:
#   https://fiveages-sim.github.io/docs/foo.html
#     ↔ https://fiveages-sim.github.io/docs/zh_CN/foo.html
# Domain-root ``/zh_CN/`` 404s (missing the /docs prefix). Absolute
# ``/docs/zh_CN/`` works on Pages but breaks local ``http.server`` previews.
html_baseurl = "https://fiveages-sim.github.io/docs/"


def _inject_language_switcher(
    app: Any,
    pagename: str,
    templatename: str,
    context: dict[str, Any],
    doctree: Any,
) -> None:
    lang = app.config.language or "en"
    if lang not in ("en", "zh_CN"):
        lang = "en"
    context["current_language"] = lang
    context["language_switcher_hrefs"] = switcher_hrefs(pagename, lang)


def _patch_literal_block_translation() -> None:
    # Sphinx wraps a translated literal block as ``::`` plus a three-space
    # indent and parses it with the page's own parser. MyST reads that as a
    # paragraph ``::`` (and ``   # comment`` as a heading), so any code block
    # with a translated comment renders as ``::`` on zh_CN. Build the
    # literal block directly instead.
    import sphinx.transforms.i18n as i18n
    from docutils import nodes

    original = i18n.publish_msgstr
    prefix = "::\n\n"

    def publish_msgstr(app, source, source_path, source_line, config, settings):
        if source.startswith(prefix):
            lines = source[len(prefix):].split("\n")
            text = "\n".join(line[3:] if line.startswith("   ") else line for line in lines)
            return nodes.literal_block(text, text)
        # A translated title arrives as ``msgstr`` plus an ``===`` underline.
        # A numbered title such as ``8. 目录结构`` is read by MyST as an
        # ordered list, so Sphinx drops the translation. Escape the dot.
        title = re.match(r"(\d+)\. (.*\n=+)$", source)
        if title:
            source = f"{title.group(1)}\\. {title.group(2)}"
        return original(app, source, source_path, source_line, config, settings)

    i18n.publish_msgstr = publish_msgstr


def setup(app: Any) -> dict[str, Any]:
    from sphinx.transforms import SphinxTransform

    _patch_literal_block_translation()

    class RestoreMystSlugs(SphinxTransform):
        # MyST stores heading anchors in env.metadata[docname]["myst_slugs"].
        # sphinx-intl republishes each translated snippet under the same
        # docname, and a snippet that itself contains a heading replaces that
        # map. zh_CN cross-doc ``#anchors`` then fail under ``-W`` even though
        # the HTML id is still on the page. Copy the full map back after Locale.
        default_priority = 30  # after sphinx.transforms.i18n.Locale (20)

        def apply(self, **kwargs: Any) -> None:
            source = str(self.document.get("source") or "")
            if "<translated>" in source:
                return
            slugs = getattr(self.document, "myst_slugs", None)
            if not slugs:
                return
            meta = self.env.metadata.setdefault(self.env.docname, {})
            meta["myst_slugs"] = slugs

    class RestoreTaskListCheckboxes(SphinxTransform):
        # MyST task boxes are raw HTML inside the item paragraph. zh_CN
        # replaces that paragraph with the translated sentence, and the box
        # is not part of the sentence, so it disappears. English already has it.
        default_priority = 25  # after sphinx.transforms.i18n.Locale (20)

        def apply(self, **kwargs: Any) -> None:
            from docutils import nodes

            html = (
                '<input class="task-list-item-checkbox" '
                'disabled="disabled" type="checkbox">'
            )
            for item in self.document.findall(nodes.list_item):
                if "task-list-item" not in (item.get("classes") or []):
                    continue
                for para in item.children:
                    if not isinstance(para, nodes.paragraph):
                        continue
                    if any(
                        isinstance(child, nodes.raw) and "checkbox" in child.astext()
                        for child in para.children
                    ):
                        break
                    para.insert(0, nodes.raw("", html, format="html"))
                    para.insert(1, nodes.Text(" "))
                    break

    app.add_transform(RestoreMystSlugs)
    app.add_transform(RestoreTaskListCheckboxes)
    app.connect("html-page-context", _inject_language_switcher)
    return {"parallel_read_safe": True}
