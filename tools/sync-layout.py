"""Copy the shared <head> tags, header and footer into every page.

Edit partials/header.html or partials/footer.html (or the PAGES table below),
then run:  python tools/sync-layout.py
Each page keeps its own content; only the marked blocks are replaced.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://aitechglobalsolutions.com"
NAME = "AI Tech Global Solutions"
INFO_EMAIL = "info@aitechglobalsolutions.com"
HR_EMAIL = "hr@aitechglobalsolutions.com"
ORG_JSONLD = (
    '<script type="application/ld+json">'
    '{"@context":"https://schema.org","@type":"Organization",'
    f'"name":"{NAME}","url":"{SITE}/","logo":"{SITE}/assets/images/logo-static.svg",'
    f'"email":"{INFO_EMAIL}",'
    '"contactPoint":['
    f'{{"@type":"ContactPoint","contactType":"customer support","email":"{INFO_EMAIL}"}},'
    f'{{"@type":"ContactPoint","contactType":"recruitment","email":"{HR_EMAIL}"}}]}}'
    '</script>'
)

# file: (title, description, canonical path or None)
PAGES = {
    "index.html": (f"{NAME} | AI Consulting, Engineering & Accessibility",
                   "AI Tech Global Solutions helps businesses adopt AI with consulting, forward deployed engineering and agentic workflows, alongside accessibility, development and testing services.",
                   "/"),
    "services.html": (f"Services | {NAME}",
                      "AI consulting, forward deployed engineering, agentic workflows, custom software development, quality assurance and digital transformation.",
                      "/services"),
    "our-work.html": (f"Our Work | {NAME}",
                      "Selected accessibility and digital transformation projects delivered by AI Tech Global Solutions.",
                      "/our-work"),
    "about.html": (f"About Us | {NAME}",
                   "Who we are: AI Tech Global Solutions combines technical expertise with deep domain knowledge to deliver digital solutions.",
                   "/about"),
    "careers.html": (f"Careers | {NAME}",
                     "Work with AI Tech Global Solutions in AI, engineering, accessibility and testing.",
                     "/careers"),
    "contact.html": (f"Contact Us | {NAME}",
                     "Get in touch with AI Tech Global Solutions about AI, accessibility, development or testing projects.",
                     "/contact"),
    "privacy.html": (f"Privacy Policy | {NAME}",
                     "How AI Tech Global Solutions handles the information you send through this website.",
                     "/privacy"),
    "404.html": (f"Page not found | {NAME}",
                 "The page you were looking for could not be found.",
                 None),
}


def head_block(title, description, path):
    lines = [
        '<meta charset="UTF-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
        f"<title>{title}</title>",
        f'<meta name="description" content="{description}">',
    ]
    if path:
        url = SITE + path
        lines += [
            f'<link rel="canonical" href="{url}">',
            f'<meta property="og:url" content="{url}">',
        ]
    else:
        lines.append('<meta name="robots" content="noindex">')
    lines += [
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{NAME}">',
        f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{description}">',
        '<link rel="icon" href="/assets/images/favicon.svg" type="image/svg+xml">',
        '<link href="/assets/css/styles.css" rel="stylesheet">',
    ]
    if path == "/":
        lines.append(ORG_JSONLD)
    return "\n    ".join(lines)


def replace_block(html, name, content, file):
    pattern = re.compile(rf"(<!-- {name}:start -->)(.*?)(<!-- {name}:end -->)", re.S)
    if not pattern.search(html):
        raise SystemExit(f"{file}: missing <!-- {name}:start/end --> markers")
    return pattern.sub(lambda m: f"{m.group(1)}\n    {content}\n    {m.group(3)}", html, count=1)


def main():
    header = (ROOT / "partials" / "header.html").read_text(encoding="utf-8").strip()
    footer = (ROOT / "partials" / "footer.html").read_text(encoding="utf-8").strip()
    for file, (title, description, path) in PAGES.items():
        page = ROOT / file
        html = page.read_text(encoding="utf-8")
        html = replace_block(html, "head", head_block(title, description, path), file)
        html = replace_block(html, "header", header, file)
        html = replace_block(html, "footer", footer, file)
        page.write_text(html, encoding="utf-8", newline="\n")
        print("synced", file)


if __name__ == "__main__":
    main()
