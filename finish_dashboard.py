from pathlib import Path

p = Path(
    "marketplace/templates/marketplace/intelligence_centre.html"
)

html = p.read_text(encoding="utf-8-sig")

css = """
<style id="alx-final-readability">
nav {
    gap: 22px;
    padding: 18px 4%;
}
nav a {
    font-size: 15px;
    font-weight: 600;
}
nav .brand {
    color: #E5C477;
}
.hero {
    padding: 38px 5%;
    background: #163B2B;
}
.hero .eyebrow {
    color: #E5C477;
}
.hero .button:not(.gold) {
    border: 1px solid #FFFFFF;
}
.panel .eyebrow {
    color: #75591D;
}
.card span {
    color: #414741;
    font-weight: 600;
}
.card strong {
    font-size: 38px;
}
td {
    font-size: 15px;
}
th {
    font-size: 14px;
}
.muted {
    color: #505650;
}
.news-card img {
    height: 320px;
    object-fit: contain;
}
a:focus-visible {
    outline: 3px solid #C5A45D;
    outline-offset: 4px;
}
@media(max-width:600px) {
    .hero h1 {
        font-size: 30px;
    }
    .container {
        padding: 18px 4%;
    }
    .panel {
        padding: 16px;
    }
    nav {
        gap: 14px;
    }
    .news-card img {
        height: 240px;
    }
}
</style>
"""

if 'id="alx-final-readability"' not in html:
    html = html.replace("</head>", css + "\n</head>")
    p.write_text(html, encoding="utf-8")

print("DASHBOARD READABILITY UPDATED")
