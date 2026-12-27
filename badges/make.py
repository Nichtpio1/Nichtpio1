"""Gets badges from shields.io and makes them larger: make.py <folder> <name>...   Without names: all that never change."""
import json, re, sys, urllib.request

LOOK = "style=flat-square&labelColor=1e1840"
FIXED = {
    "new": f"badge/launcher-new-7a34c4?{LOOK}", "in-beta": f"badge/status-beta-7a34c4?{LOOK}", "open-source": f"badge/code-open-7a34c4?{LOOK}",
    "swift": "badge/Swift-1e1840?style=flat-square&logo=swift&logoColor=ff9f45", "objc": "badge/Objective--C-1e1840?style=flat-square&logo=apple&logoColor=white",
    "cplusplus": f"badge/C%2B%2B-1e1840?style=flat-square&logo=cplusplus&logoColor=8fb8ff", "java": "badge/Java-1e1840?style=flat-square&logo=openjdk&logoColor=white",
    "csharp": "badge/C%23-1e1840?style=flat-square&logo=dotnet&logoColor=d79bff", "python": "badge/Python-1e1840?style=flat-square&logo=python&logoColor=ffcf6b",
    "actions": "badge/GitHub_Actions-1e1840?style=flat-square&logo=githubactions&logoColor=a9b7e0",
}
NUMBERS = {
    "stars": f"github/stars/Nichtpio1/crystall-games?color=7a34c4&{LOOK}",
}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "curl/8"}), timeout=30).read().decode()

folder, names = sys.argv[1], sys.argv[2:] or list(FIXED)
for name in names:
    if name == "ios-downloads":
        # The count of Crystall's website: shields.io only adds up the newest 100 releases
        number = json.loads(get("https://nichtpio1.github.io/crystall-ios/downloads.json"))["ios"]
        NUMBERS[name] = f"badge/downloads-{number:,}-7a34c4?{LOOK}".replace(",", "%2C")
    svg = get("https://img.shields.io/" + (FIXED | NUMBERS)[name])
    w, h = map(float, re.search(r'<svg[^>]*?width="([\d.]+)"[^>]*?height="([\d.]+)"', svg).groups())
    # A badge that says the number is not there must not take the place of a good one
    if h != 20 or name in NUMBERS and not re.search(r">\d[\d.,]*[kM]?<", svg):
        sys.exit(f"{name}: no number")
    svg = re.sub(r'(<svg[^>]*?)width="[\d.]+"([^>]*?)height="[\d.]+"', rf'\g<1>width="{w * 1.4:g}"\g<2>height="28" viewBox="0 0 {w:g} {h:g}"', svg, count=1)
    open(f"{folder}/{name}.svg", "w", encoding="utf-8", newline="\n").write(svg)
    print(name, round(w * 1.4))
