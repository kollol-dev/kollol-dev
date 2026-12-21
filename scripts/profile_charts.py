"""Render public GitHub activity and repository-language charts using GitHub CLI."""
import json
import math
import subprocess
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from html import escape
from pathlib import Path

OWNER = "kollol-dev"
ASSETS = Path(__file__).resolve().parents[1] / "assets"


def github(*args):
    return json.loads(subprocess.check_output(["gh", "api", *args], text=True))


def label(x, y, value, size=16, color="#e8ddeb", anchor="start"):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
            f'text-anchor="{anchor}">{escape(str(value))}</text>')


def save(name, title, shapes):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 200" '
           f'font-family="Arial,sans-serif" role="img"><title>{escape(title)}</title>'
           f'<rect width="640" height="200" rx="12" fill="#251c37"/>'
           + label(24, 34, title, 22, "#fff3ea") + ''.join(shapes) + '</svg>\n')
    (ASSETS / name).write_text(svg)


def activity():
    query = """query($owner:String!){
      user(login:$owner){contributionsCollection{contributionCalendar{
        weeks{contributionDays{date contributionCount}}
      }}}
    }"""
    data = github("graphql", "-f", f"query={query}", "-f", f"owner={OWNER}")
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    daily = {date.fromisoformat(d["date"]): d["contributionCount"]
             for week in weeks for d in week["contributionDays"]}
    # End on Sunday so every displayed week covers seven complete days.
    today = datetime.now(timezone.utc).date()
    end = today - timedelta(days=today.weekday() + 1)
    weeks = [end - timedelta(weeks=i) for i in reversed(range(12))]
    totals = [sum(daily[w - timedelta(days=i)] for i in range(7)) for w in weeks]
    peak = max(1, math.ceil(max(totals) / 4) * 4)
    shapes = []
    for tick in (0, peak // 2, peak):
        y = 153 - 83 * tick / peak
        shapes.extend([f'<path d="M52 {y}h563" stroke="#52425f"/>', label(42,y+5,tick,14,anchor="end")])
    points = [(54 + 50*i, round(153 - 83*v/peak, 1)) for i,v in enumerate(totals)]
    coords = ' '.join(f'{x},{y}' for x,y in points)
    shapes.append(f'<polygon points="54,153 {coords} 604,153" fill="#4e394f"/>')
    shapes.append(f'<polyline points="{coords}" fill="none" stroke="#ffae98" stroke-width="3"/>')
    for (x,y),week,total in zip(points,weeks,totals):
        shapes.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#ffd8b2"><title>{week}: {total}</title></circle>')
    shapes.extend([label(54,182,weeks[0].strftime('%d %b')), label(605,182,end.strftime('%d %b %Y'),anchor="end")])
    save("weekly.svg","Weekly contributions",shapes)


def languages():
    pages = github("--paginate", "--slurp", f"users/{OWNER}/repos?type=owner&per_page=100")
    counts = Counter(r["language"] for page in pages for r in page if not r["fork"] and r["language"])
    shapes = []
    for i,(name,count) in enumerate(counts.most_common(5)):
        y = 65 + 28*i
        width = 330*count/max(counts.values())
        shapes.extend([label(24,y,name),f'<rect x="165" y="{y-12}" width="{width}" height="12" rx="6" fill="#78d9ce"/>',
                       label(510,y,f'{count} repo' if count==1 else f'{count} repos')])
    save("languages.svg","Primary language of public repos · top five",shapes)


if __name__ == "__main__":
    activity()
    languages()
