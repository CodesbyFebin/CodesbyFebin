"""Generate profile assets from actual GitHub/DEV data, using only the standard library."""
import argparse
import datetime as dt
import html
import json
import math
import os
from pathlib import Path
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "generated"
USER = "CodesbyFebin"
THEMES = {
    "dark": ("#09131f", "#e6f4ff", "#a4b9ca", "#26d9c4", "#153041"),
    "light": ("#f4fafb", "#102c3b", "#465d6a", "#087e75", "#dce9ec"),
}
QUERY = """query($login:String!) {
 user(login:$login) {
   login repositories(privacy:PUBLIC,ownerAffiliations:OWNER){totalCount}
   followers{totalCount} following{totalCount} starredRepositories{totalCount}
   contributionsCollection {
     contributionCalendar {totalContributions weeks {contributionDays {date weekday contributionCount}}}
   }
 }
}"""

def fetch(url, payload=None, token=None):
    headers = {"Accept":"application/json","User-Agent":"CodesbyFebin-profile-v3"}
    if token:
        headers["Authorization"] = "Bearer " + token
    if payload is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, headers=headers,
        data=json.dumps(payload).encode() if payload is not None else None)
    with urllib.request.urlopen(req, timeout=40) as response:
        return json.load(response)

def svg(theme, title, description, body, height=220):
    bg, fg, muted, accent, border = THEMES[theme]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {height}" role="img" aria-labelledby="t d">
<title id="t">{html.escape(title)}</title><desc id="d">{html.escape(description)}</desc>
<rect x="1" y="1" width="998" height="{height-2}" rx="18" fill="{bg}" stroke="{border}"/>
<g font-family="Arial,Helvetica,sans-serif" fill="{fg}">{body}</g></svg>'''

def write(name, data):
    ET.fromstring(data)
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(data + "\n", encoding="utf-8")

def label(x,y,text,fill,size=15,weight=400):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}">{html.escape(str(text))}</text>'

def metrics(theme, values, stamp):
    _,fg,muted,accent,border = THEMES[theme]
    body=label(28,38,"GITHUB  /  TELEMETRY",accent,17,700)+label(28,62,stamp,muted,14)
    for i,(name,value) in enumerate(values):
        x=28+i*194
        body+=f'<rect x="{x}" y="82" width="178" height="108" rx="12" fill="none" stroke="{border}"/>'
        body+=label(x+12,120,f"{value:,}" if isinstance(value,int) else value,fg,31,700)
        body+=label(x+12,154,name,muted,14)
    return svg(theme,"GitHub metrics",stamp+"; "+", ".join(f"{n}: {v}" for n,v in values),body)

def skyline(theme, calendar, stamp):
    _,fg,muted,accent,border=THEMES[theme]
    weeks=calendar["weeks"]
    if not 1 <= len(weeks) <= 54:
        raise ValueError("Unexpected calendar size")
    days=[d for w in weeks for d in w["contributionDays"]]
    if not days or any(not isinstance(d["contributionCount"],int) or d["contributionCount"]<0 for d in days):
        raise ValueError("Invalid day counts")
    max_count=max(d["contributionCount"] for d in days)
    body=label(28,38,"CONTRIBUTION SKYLINE",accent,18,700)
    body+=label(28,62,stamp,muted,14)
    # Isometric, one column per day: logarithmic height preserves low and high values.
    for j,w in enumerate(weeks):
        for d in sorted(w["contributionDays"],key=lambda d:-d["weekday"]):
            k=d["weekday"]; n=d["contributionCount"]; x=41+j*16+k*6; y=211-k*6
            h=0 if n==0 else round(6+91*math.log1p(n)/math.log1p(max_count))
            c=accent if n else border
            body+=f'<g><title>{html.escape(d["date"])}: {n} contributions</title><path d="M{x},{y-h} l7,-4 10,4 -7,4Z" fill="{c}"/>'
            if h:
                body+=f'<path d="M{x},{y-h} l10,4 v{h} l-10,-4Z" fill="{c}" opacity=".65"/><path d="M{x+10},{y-h+4} l7,-4 v{h} l-7,4Z" fill="{c}" opacity=".4"/>'
            body+='</g>'
    body+=label(28,248,f"{days[0]['date']} to {days[-1]['date']}  |  one column per day  |  height = log-scaled count  |  busiest day: {max_count}",muted,14)
    return svg(theme,"Isometric contribution calendar",f"{calendar['totalContributions']} contributions; {stamp}. Height shows log-scaled daily count.",body,272)

def pending(theme, name):
    _,fg,muted,accent,_=THEMES[theme]
    return svg(theme,name,"No live contribution grid fetched yet.",label(28,70,name,accent,24,700)+label(28,105,"Awaiting the first successful GitHub Actions refresh.",fg,18)+label(28,139,"No synthetic contributions are displayed.",muted,15),170)

def github():
    token=os.environ.get("GITHUB_TOKEN")
    if not token: raise RuntimeError("GITHUB_TOKEN required")
    data=fetch("https://api.github.com/graphql",{"query":QUERY,"variables":{"login":USER}},token)
    if data.get("errors") or not data.get("data",{}).get("user"):
        raise RuntimeError("GitHub GraphQL did not return the requested user/calendar; check token access")
    u=data["data"]["user"]
    if u["login"].lower()!=USER.lower(): raise ValueError("Wrong GitHub account")
    cal=u["contributionsCollection"]["contributionCalendar"]
    values=[("Public repositories",u["repositories"]["totalCount"]),("Followers",u["followers"]["totalCount"]),("Following",u["following"]["totalCount"]),("Starred repos",u["starredRepositories"]["totalCount"]),("Contributions (year)",cal["totalContributions"])]
    if any(not isinstance(v,int) or v<0 for _,v in values): raise ValueError("Invalid metrics")
    stamp="GitHub API · refreshed "+dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")+" UTC"
    for theme in THEMES:
        write(f"metrics-{theme}.svg",metrics(theme,values,stamp))
        write(f"skyline-{theme}.svg",skyline(theme,cal,stamp))

def articles():
    data=fetch("https://dev.to/api/articles?username=codesbyfebin&per_page=5")
    if not isinstance(data,list): raise ValueError("Invalid DEV API response")
    lines=[]
    for article in data[:5]:
        url=article["url"]
        parsed=urllib.parse.urlsplit(url)
        if parsed.scheme!="https" or parsed.netloc!="dev.to" or any(c.isspace() or c in "<>" for c in url):
            raise ValueError("Unexpected article URL")
        title=html.escape(" ".join(article["title"].split()),quote=False)
        title=re.sub(r"([\\\[\]*_~`])",r"\\\1",title)
        date=dt.date.fromisoformat(article["published_at"][:10])
        lines.append(f"- [{title}](<{url}>) — {date}")
    if not lines: lines=["No published articles returned by DEV at the last refresh."]
    lines.append("\n<sub>Source: DEV API · updated "+dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")+" UTC.</sub>")
    path=ROOT.parent/"README.md"; old=path.read_text()
    start="<!-- DEV:START -->"; end="<!-- DEV:END -->"
    if old.count(start)!=1 or old.count(end)!=1: raise ValueError("DEV markers missing or duplicated")
    before, tail=old.split(start); _, after=tail.split(end)
    path.write_text(before+start+"\n"+"\n".join(lines)+"\n"+end+after)

def bootstrap():
    for theme in THEMES:
        write(f"metrics-{theme}.svg",metrics(theme,[("Repositories",278),("Followers",12),("Following",98),("Starred repos",101),("Contributions (year)",4126)],"Supplied GitHub profile snapshot · 2026-12-18 · awaiting API refresh"))
        for name, title in [("skyline","Contribution skyline"),("snake","Contribution snake"),("pacman","Pac-Man contribution graph")]:
            write(f"{name}-{theme}.svg",pending(theme,title))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=["bootstrap","github","articles"])
    args=p.parse_args()
    {"bootstrap":bootstrap,"github":github,"articles":articles}[args.mode]()
