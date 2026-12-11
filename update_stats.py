from pathlib import Path
from urllib.request import urlopen
import xml.etree.ElementTree as ET

url = ("https://github-profile-summary-cards.vercel.app/api/cards/stats"
       "?username=Mitsubi842007&theme=github_dark&bg_color=0D1117"
       "&title_color=FF91BC&icon_color=FF91BC&text_color=E6EDF3")
with urlopen(url, timeout=60) as response:
    card = ET.parse(response).getroot()

ns = "http://www.w3.org/2000/svg"
ET.register_namespace("", ns)
if "Total Commits" not in "".join(card.itertext()):
    raise ValueError("The provider did not return a stats card")
card.attrib.update(width="420", height="156", viewBox="0 0 420 156")
# Keep the original typography and circular logo proportional.
group = card.find(f"{{{ns}}}g")
border = group.find(f"{{{ns}}}rect")
group.remove(border)
border.attrib.update(x="0.5", y="0.5", width="419", height="155")
card.insert(0, border)
group.set("transform", "scale(0.78)")
logo = group.find(".//*[@transform='translate(220,20)']")
logo.set("transform", "translate(405,20)")
for item in group.iter(f"{{{ns}}}text"):
    if (item.text or "").strip()[:1].isdigit():
        item.set("x", "235")
ET.ElementTree(card).write(Path("mitsubi-stats.svg"), encoding="utf-8")
