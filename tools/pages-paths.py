"""Resolve root-relative links under the GitHub Pages project prefix."""

import re
from urllib.parse import urlsplit


ROOT_URL = re.compile(r"""(\s(?:href|src|poster|data-src)\s*=\s*['"])/(?!/)""", re.IGNORECASE)


def on_post_page(output, *, page, config):
    base_path = urlsplit(config.site_url).path.rstrip("/")
    if not base_path:
        return output

    return ROOT_URL.sub(lambda match: f"{match[1]}{base_path}/", output)
