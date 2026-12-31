"""Check the security rules used by the static Omas Farms pages."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("index.html", "about.html", "products.html", "gallery.html", "team.html", "contact.html")
POLICY = (
    "default-src 'none'; script-src 'self'; script-src-attr 'none'; "
    "style-src 'self' https://fonts.googleapis.com; style-src-attr 'none'; "
    "font-src 'self' https://fonts.gstatic.com; img-src 'self'; connect-src 'none'; "
    "object-src 'none'; frame-src 'none'; worker-src 'none'; media-src 'none'; "
    "manifest-src 'none'; base-uri 'none'; form-action 'none'; upgrade-insecure-requests"
)


class SecurityCheck(HTMLParser):
    def __init__(self):
        super().__init__()
        self.errors = []
        self.policies = 0
        self.referrers = 0
        self.in_script = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta" and (a.get("http-equiv") or "").lower() == "content-security-policy":
            self.policies += 1
            if a.get("content") != POLICY:
                self.errors.append("Unexpected Content Security Policy")
        if tag == "meta" and (a.get("name") or "").lower() == "referrer":
            self.referrers += 1
            if a.get("content") != "no-referrer":
                self.errors.append("Unexpected referrer policy")
        if tag in {"base", "iframe", "object", "embed", "form", "style"}:
            self.errors.append(f"Unexpected <{tag}> element")
        if any(k == "style" or k.startswith("on") for k in a):
            self.errors.append(f"Inline style or event on <{tag}>")
        if tag == "script":
            self.in_script = True
            if a.get("src") != "js/site.js":
                self.errors.append("Unexpected script source")
        for key in ("href", "src"):
            value = a.get(key)
            if not value:
                continue
            parsed = urlsplit(value.strip())
            if parsed.scheme.lower() not in {"", "https", "mailto", "tel"} or value.startswith("//"):
                self.errors.append(f"Unsafe {key} on <{tag}>")
        if (a.get("target") or "").lower() == "_blank":
            if not {"noopener", "noreferrer"} <= set((a.get("rel") or "").lower().split()):
                self.errors.append("New tab link lacks noopener or noreferrer")

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_script = False

    def handle_data(self, data):
        if self.in_script and data.strip():
            self.errors.append("Inline script content")


def main():
    failures = []
    for page in PAGES:
        check = SecurityCheck()
        check.feed((ROOT / page).read_text(encoding="utf-8"))
        if check.policies != 1 or check.referrers != 1:
            check.errors.append("Expected one CSP and one referrer policy")
        failures.extend(f"{page}: {error}" for error in check.errors)
    if failures:
        raise SystemExit("\n".join(failures))
    print(f"Security checks passed for {len(PAGES)} pages.")


if __name__ == "__main__":
    main()
