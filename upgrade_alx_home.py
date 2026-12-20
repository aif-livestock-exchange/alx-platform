from pathlib import Path
from datetime import datetime
import shutil
import re

home = Path("marketplace/templates/marketplace/alx_home.html")
html = home.read_text(encoding="utf-8-sig")

section = """
<section id="alx-founding-farm" style="background:#163B2B;color:#FFFFFF;padding:35px;border-radius:12px;margin:30px 0;border-bottom:4px solid #C5A45D;">

<p style="color:#E5C477;font-weight:bold;letter-spacing:2px;">
ALX FOUNDING FARM
</p>

<h2 style="color:#FFFFFF;font-size:30px;">
Ayanshola International Farms
</h2>

<p style="color:#F8F6EF;font-size:16px;">
The agricultural business behind AIF Livestock Exchange.
Developing structured livestock operations, market intelligence
and professional farm partnerships.
</p>

<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:20px;">

<a href="/farm-network/" style="background:#C5A45D;color:#242424;padding:12px 20px;border-radius:6px;text-decoration:none;font-weight:bold;">
Explore Farm Network
</a>

<a href="/partnerships/" style="border:1px solid white;color:white;padding:12px 20px;border-radius:6px;text-decoration:none;">
Become a Partner
</a>

<a href="/news/" style="border:1px solid white;color:white;padding:12px 20px;border-radius:6px;text-decoration:none;">
News and Publications
</a>

</div>
</section>
"""

if 'id="alx-founding-farm"' not in html:
    match = re.search(
        r'<h([1-6])\b[^>]*>\s*One Platform\.\s*Better Opportunities\.\s*</h\1>',
        html,
        re.I
    )

    if match:
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        shutil.copy2(home, home.with_suffix(".html." + stamp + ".bak"))
        html = html[:match.start()] + section + html[match.start():]
        home.write_text(html, encoding="utf-8")
        print("FOUNDING FARM SECTION INSTALLED")
    else:
        print("HOMEPAGE UNCHANGED: heading not located")
else:
    print("FOUNDING FARM SECTION ALREADY INSTALLED")
