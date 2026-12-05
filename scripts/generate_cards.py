import os
import json
import urllib.request
from datetime import datetime, timezone

USERNAME = "AttarMohammadKaif"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
os.makedirs("assets", exist_ok=True)


def fetch_github_stats():
    headers = {"Accept": "application/vnd.github+json"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"

    req = urllib.request.Request(f"https://api.github.com/users/{USERNAME}", headers=headers)
    with urllib.request.urlopen(req) as resp:
        user = json.loads(resp.read().decode())

    followers = user.get("followers", 0)
    following = user.get("following", 0)
    repos = user.get("public_repos", 0)

    months = ["Dec", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]
    monthly_counts = [0] * 12
    total_contribs = 0
    active_days = 0
    longest_streak = 0
    current_streak = 0
    best_day_count = 0
    best_day_date = "N/A"

    if TOKEN:
        query = """
        query($login: String!) {
          user(login: $login) {
            contributionsCollection {
              contributionCalendar {
                totalContributions
                weeks {
                  contributionDays {
                    contributionCount
                    date
                  }
                }
              }
            }
          }
        }
        """
        gql_req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=json.dumps({"query": query, "variables": {"login": USERNAME}}).encode(),
            headers={**headers, "Content-Type": "application/json"},
        )
        with urllib.request.urlopen(gql_req) as resp:
            gql_data = json.loads(resp.read().decode())

        cal = gql_data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
        total_contribs = cal["totalContributions"]

        days = [d for w in cal["weeks"] for d in w["contributionDays"]]
        temp_streak = 0
        month_map = {}

        for d in days:
            c = d["contributionCount"]
            dt = datetime.strptime(d["date"], "%Y-%m-%d")
            m_key = dt.strftime("%b")
            month_map[m_key] = month_map.get(m_key, 0) + c
            if c > 0:
                active_days += 1
                temp_streak += 1
                longest_streak = max(longest_streak, temp_streak)
                if c >= best_day_count:
                    best_day_count = c
                    best_day_date = dt.strftime("%d %b")
            else:
                temp_streak = 0

        for d in reversed(days):
            if d["contributionCount"] > 0:
                current_streak += 1
            elif d["date"] != datetime.now(timezone.utc).strftime("%Y-%m-%d"):
                break

        monthly_counts = [month_map.get(m, 0) for m in months]

    return {
        "followers": followers,
        "following": following,
        "repos": repos,
        "total_contribs": total_contribs,
        "months": months,
        "monthly_counts": monthly_counts,
        "active_days": active_days,
        "longest_streak": longest_streak,
        "current_streak": current_streak,
        "best_day_count": best_day_count,
        "best_day_date": best_day_date,
        "updated": datetime.now(timezone.utc).strftime("Updated %d %b %Y, %H:%M UTC"),
    }


def write_svg(filename, content):
    with open(f"assets/{filename}", "w", encoding="utf-8") as f:
        f.write(content.strip())


# 1. HERO BANNER
write_svg(
    "hero.svg",
    """
<svg width="1200" height="340" viewBox="0 0 1200 340" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1200" y2="340" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#071329"/>
      <stop offset="50%" stop-color="#060D1A"/>
      <stop offset="100%" stop-color="#040812"/>
    </linearGradient>
    <radialGradient id="glow" cx="25%" cy="50%" r="45%">
      <stop offset="0%" stop-color="#1D4ED8" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#060D1A" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#1E293B" stroke-width="0.6" stroke-opacity="0.4"/>
    </pattern>
  </defs>
  <rect width="1200" height="340" rx="14" fill="url(#bg)"/>
  <rect width="1200" height="340" rx="14" fill="url(#grid)"/>
  <rect width="1200" height="340" rx="14" fill="url(#glow)"/>
  <rect x="0.5" y="0.5" width="1199" height="339" rx="13.5" stroke="#1E293B"/>

  <rect x="70" y="45" width="250" height="250" rx="22" fill="#0B162C" stroke="#2563EB" stroke-width="2"/>
  <circle cx="195" cy="145" r="52" fill="#1D4ED8" fill-opacity="0.25" stroke="#3B82F6" stroke-width="2"/>
  <text x="195" y="160" text-anchor="middle" fill="#FFFFFF" font-family="Segoe UI, Arial, sans-serif" font-size="42" font-weight="800" letter-spacing="2">AMK</text>
  <rect x="115" y="225" width="160" height="32" rx="16" fill="#1E293B"/>
  <circle cx="136" cy="241" r="5" fill="#22C55E"/>
  <text x="204" y="246" text-anchor="middle" fill="#E2E8F0" font-family="Consolas, monospace" font-size="13" font-weight="600">OPEN TO WORK</text>

  <text x="390" y="78" fill="#3B82F6" font-family="Consolas, monospace" font-size="16" font-weight="600">&gt; hello, world. I am</text>
  <text x="390" y="138" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="56" letter-spacing="2">ATTAR MOHAMAD <tspan fill="#2563EB">KAIF</tspan></text>
  <text x="390" y="174" fill="#CBD5E1" font-family="Segoe UI, Arial, sans-serif" font-size="20" font-weight="600">Software Engineer  |  Data &amp; AI/ML Developer</text>

  <rect x="390" y="192" width="110" height="26" rx="13" fill="#0F172A" stroke="#1D4ED8"/>
  <text x="445" y="209" text-anchor="middle" fill="#60A5FA" font-family="Consolas, monospace" font-size="12" font-weight="700">BACKEND</text>

  <rect x="510" y="192" width="135" height="26" rx="13" fill="#0F172A" stroke="#1D4ED8"/>
  <text x="577" y="209" text-anchor="middle" fill="#60A5FA" font-family="Consolas, monospace" font-size="12" font-weight="700">DATA &amp; ETL</text>

  <rect x="655" y="192" width="110" height="26" rx="13" fill="#0F172A" stroke="#1D4ED8"/>
  <text x="710" y="209" text-anchor="middle" fill="#60A5FA" font-family="Consolas, monospace" font-size="12" font-weight="700">AI / ML</text>

  <text x="390" y="252" fill="#94A3B8" font-family="Consolas, monospace" font-size="15">Building scalable REST APIs, star-schema SQL models,</text>
  <text x="390" y="274" fill="#94A3B8" font-family="Consolas, monospace" font-size="15">and data-driven applications with Python &amp; React.</text>

  <circle cx="396" cy="304" r="4.5" fill="#2563EB"/>
  <text x="410" y="309" fill="#64748B" font-family="Consolas, monospace" font-size="13" font-weight="700" letter-spacing="1">PUNE, INDIA  /  B.TECH CSE (8.5 CGPA)</text>
</svg>
""",
)

# 2. SECTION HEADERS (01 to 06 — escaped &amp;)
headers_meta = [
    ("header-01.svg", "01", "ABOUT ME", 220),
    ("header-02.svg", "02", "TECH STACK", 240),
    ("header-03.svg", "03", "GITHUB ANALYTICS", 320),
    ("header-04.svg", "04", "TROPHIES &amp; ACHIEVEMENTS", 410),
    ("header-05.svg", "05", "FEATURED PROJECTS", 330),
    ("header-06.svg", "06", "LET'S CONNECT", 270),
]
for fname, num, title, line_x in headers_meta:
    write_svg(
        fname,
        f"""
<svg width="1200" height="54" viewBox="0 0 1200 54" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="1200" height="54" rx="8" fill="#060D1A" stroke="#1E293B"/>
  <rect x="16" y="13" width="34" height="28" rx="6" fill="#0F172A" stroke="#1D4ED8"/>
  <text x="33" y="32" text-anchor="middle" fill="#3B82F6" font-family="Consolas, monospace" font-size="13" font-weight="700">{num}</text>
  <text x="64" y="35" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="24" letter-spacing="1.5">{title}</text>
  <line x1="{line_x}" y1="27" x2="1180" y2="27" stroke="#1E293B" stroke-width="1.5"/>
</svg>
""",
    )

# 3. ABOUT ME TERMINAL + BEYOND THE TERMINAL (Vector icons instead of emojis)
write_svg(
    "about.svg",
    """
<svg width="1200" height="295" viewBox="0 0 1200 295" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="735" height="295" rx="12" fill="#060D1A" stroke="#1E293B"/>
  <circle cx="24" cy="22" r="5.5" fill="#2563EB"/>
  <circle cx="42" cy="22" r="5.5" fill="#1D4ED8"/>
  <circle cx="60" cy="22" r="5.5" fill="#1E3A8A"/>
  <text x="715" y="26" text-anchor="end" fill="#64748B" font-family="Consolas, monospace" font-size="13">~/about.sh</text>
  <line x1="0" y1="42" x2="735" y2="42" stroke="#1E293B"/>

  <text x="28" y="76" fill="#3B82F6" font-family="Consolas, monospace" font-size="15" font-weight="700">$ whoami</text>
  <text x="28" y="100" fill="#E2E8F0" font-family="Consolas, monospace" font-size="15">attar mohamad kaif · software &amp; data engineer (ex-Bluestock Fintech)</text>

  <text x="28" y="140" fill="#3B82F6" font-family="Consolas, monospace" font-size="15" font-weight="700">$ cat focus.txt</text>
  <text x="28" y="164" fill="#E2E8F0" font-family="Consolas, monospace" font-size="15">Python · SQL · PL/SQL · Django · FastAPI · React</text>
  <text x="28" y="188" fill="#E2E8F0" font-family="Consolas, monospace" font-size="15">ETL Pipelines · Star Schema · Power BI · scikit-learn</text>

  <text x="28" y="228" fill="#3B82F6" font-family="Consolas, monospace" font-size="15" font-weight="700">$ echo $LOCATION</text>
  <text x="28" y="252" fill="#E2E8F0" font-family="Consolas, monospace" font-size="15">Pune, Maharashtra, India</text>
  <text x="28" y="276" fill="#3B82F6" font-family="Consolas, monospace" font-size="15">$ _</text>

  <rect x="755" y="0" width="445" height="295" rx="12" fill="#060D1A" stroke="#1E293B"/>
  <text x="785" y="38" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="21" letter-spacing="1">BEYOND THE TERMINAL</text>

  <!-- Item 1 -->
  <rect x="785" y="64" width="46" height="46" rx="10" fill="#0F172A" stroke="#1D4ED8"/>
  <path d="M801 96H815M803 92H813L811 82L814 78H802L805 82L803 92Z" stroke="#60A5FA" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="848" y="84" fill="#FFFFFF" font-family="Segoe UI, Arial, sans-serif" font-size="17" font-weight="700">Chess &amp; Logic Puzzles</text>
  <text x="848" y="104" fill="#64748B" font-family="Consolas, monospace" font-size="13">Strategic thinking off-duty</text>

  <!-- Item 2 -->
  <rect x="785" y="136" width="46" height="46" rx="10" fill="#0F172A" stroke="#1D4ED8"/>
  <circle cx="808" cy="159" r="10" stroke="#60A5FA" stroke-width="2"/>
  <path d="M802 153C806 157 806 161 802 165M814 153C810 157 810 161 814 165" stroke="#60A5FA" stroke-width="1.8" stroke-linecap="round"/>
  <text x="848" y="156" fill="#FFFFFF" font-family="Segoe UI, Arial, sans-serif" font-size="17" font-weight="700">Cricket &amp; Badminton</text>
  <text x="848" y="176" fill="#64748B" font-family="Consolas, monospace" font-size="13">Team sports &amp; fitness</text>

  <!-- Item 3 -->
  <rect x="785" y="208" width="46" height="46" rx="10" fill="#0F172A" stroke="#1D4ED8"/>
  <path d="M799 223H806C807.5 223 808 224 808 225.5V239C808 238 807 237 805.5 237H799V223ZM817 223H810C808.5 223 808 224 808 225.5V239C808 238 809 237 810.5 237H817V223Z" stroke="#60A5FA" stroke-width="2" stroke-linejoin="round"/>
  <text x="848" y="228" fill="#FFFFFF" font-family="Segoe UI, Arial, sans-serif" font-size="17" font-weight="700">Reading &amp; Public Speaking</text>
  <text x="848" y="248" fill="#64748B" font-family="Consolas, monospace" font-size="13">University Best Anchor &amp; Coordinator</text>
</svg>
""",
)

# 4. TECH STACK CARD
stack_rows = [
    ("LANGUAGES &amp; CORE", ["Python (OOP)", "SQL", "PL/SQL", "DSA", "JavaScript (ES6+)", "HTML5 / CSS3"]),
    ("BACKEND &amp; WEB", ["Django", "Django REST", "FastAPI", "SQLAlchemy", "Pydantic", "React"]),
    ("DATABASES &amp; TUNING", ["MySQL", "SQL Server", "Oracle", "MongoDB", "Window Functions", "Triggers &amp; Indexes"]),
    ("DATA ENG &amp; BI", ["ETL Pipelines", "Star Schema", "Power BI", "Tableau", "Pandas / NumPy", "Advanced Excel"]),
    ("AI, ML &amp; NLP", ["scikit-learn", "NLTK &amp; TF-IDF", "Classification", "Regression", "A/B Testing", "Matplotlib / Seaborn"]),
    ("TOOLS &amp; SECURITY", ["Git &amp; GitHub", "Postman", "Swagger / OpenAPI", "Streamlit", "Figma", "Cisco Packet Tracer"]),
]

rows_svg = ""
for idx, (cat, pills) in enumerate(stack_rows):
    y = 85 + idx * 54
    rows_svg += f'<text x="36" y="{y + 21}" fill="#2563EB" font-family="Consolas, monospace" font-size="13" font-weight="700" letter-spacing="1">{cat}</text>\n'
    x_cursor = 245
    for pill in pills:
        clean_len = len(pill.replace("&amp;", "&"))
        w = max(84, clean_len * 9 + 28)
        rows_svg += f'<rect x="{x_cursor}" y="{y}" width="{w}" height="32" rx="7" fill="#0B1324" stroke="#1E293B"/>\n'
        rows_svg += f'<text x="{x_cursor + w/2}" y="{y + 21}" text-anchor="middle" fill="#E2E8F0" font-family="Segoe UI, Arial, sans-serif" font-size="13" font-weight="600">{pill}</text>\n'
        x_cursor += w + 12

write_svg(
    "stack.svg",
    f"""
<svg width="1200" height="430" viewBox="0 0 1200 430" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="1200" height="430" rx="14" fill="#060D1A" stroke="#1E293B"/>
  <text x="36" y="46" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="24" letter-spacing="1.5">STACK</text>
  <line x1="112" y1="38" x2="155" y2="38" stroke="#2563EB" stroke-width="3"/>
  {rows_svg}
</svg>
""",
)

# 5. GITHUB ANALYTICS CARD
stats = fetch_github_stats()
max_m = max(stats["monthly_counts"] + [1])
bars_svg = ""
for i, (m, val) in enumerate(zip(stats["months"], stats["monthly_counts"])):
    bx = 55 + i * 62
    bar_h = max(8, int((val / max_m) * 115))
    by = 325 - bar_h
    fill = "#2563EB" if val == max_m and val > 0 else "#1D4ED8"
    bars_svg += f'<text x="{bx + 16}" y="{by - 8}" text-anchor="middle" fill="#CBD5E1" font-family="Consolas, monospace" font-size="12" font-weight="700">{val}</text>\n'
    bars_svg += f'<rect x="{bx}" y="{by}" width="32" height="{bar_h}" rx="5" fill="{fill}"/>\n'
    bars_svg += f'<text x="{bx + 16}" y="346" text-anchor="middle" fill="#64748B" font-family="Consolas, monospace" font-size="12">{m}</text>\n'

write_svg(
    "analytics.svg",
    f"""
<svg width="1200" height="405" viewBox="0 0 1200 405" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="1200" height="405" rx="14" fill="#060D1A" stroke="#1E293B"/>

  <rect x="28" y="24" width="272" height="105" rx="10" fill="#091224" stroke="#1E293B"/>
  <text x="52" y="76" fill="#2563EB" font-family="Impact, Arial Black, sans-serif" font-size="40">{stats['followers']}</text>
  <text x="52" y="102" fill="#64748B" font-family="Consolas, monospace" font-size="12" font-weight="700">FOLLOWERS</text>

  <rect x="318" y="24" width="272" height="105" rx="10" fill="#091224" stroke="#1E293B"/>
  <text x="342" y="76" fill="#2563EB" font-family="Impact, Arial Black, sans-serif" font-size="40">{stats['following']}</text>
  <text x="342" y="102" fill="#64748B" font-family="Consolas, monospace" font-size="12" font-weight="700">FOLLOWING</text>

  <rect x="608" y="24" width="272" height="105" rx="10" fill="#091224" stroke="#1E293B"/>
  <text x="632" y="76" fill="#2563EB" font-family="Impact, Arial Black, sans-serif" font-size="40">{stats['repos']}</text>
  <text x="632" y="102" fill="#64748B" font-family="Consolas, monospace" font-size="12" font-weight="700">REPOSITORIES</text>

  <rect x="898" y="24" width="274" height="105" rx="10" fill="#091224" stroke="#1E293B"/>
  <text x="922" y="76" fill="#2563EB" font-family="Impact, Arial Black, sans-serif" font-size="40">{stats['total_contribs']}</text>
  <text x="922" y="102" fill="#64748B" font-family="Consolas, monospace" font-size="12" font-weight="700">CONTRIBUTIONS</text>

  <rect x="28" y="148" width="790" height="225" rx="10" fill="#091224" stroke="#1E293B"/>
  <text x="52" y="180" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="18" letter-spacing="1">CONTRIBUTIONS PER MONTH</text>
  {bars_svg}

  <rect x="836" y="148" width="336" height="225" rx="10" fill="#091224" stroke="#1E293B"/>
  <text x="860" y="182" fill="#64748B" font-family="Consolas, monospace" font-size="12" font-weight="700">ACTIVE DAYS</text>
  <text x="860" y="206" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="22">{stats['active_days']}</text>

  <text x="860" y="236" fill="#64748B" font-family="Consolas, monospace" font-size="12" font-weight="700">LONGEST STREAK</text>
  <text x="860" y="260" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="22">{stats['longest_streak']} days</text>

  <text x="860" y="290" fill="#64748B" font-family="Consolas, monospace" font-size="12" font-weight="700">CURRENT STREAK</text>
  <text x="860" y="314" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="22">{stats['current_streak']} days</text>

  <text x="860" y="342" fill="#64748B" font-family="Consolas, monospace" font-size="12" font-weight="700">BEST DAY</text>
  <text x="860" y="364" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="20">{stats['best_day_count']} · {stats['best_day_date']}</text>

  <text x="1172" y="392" text-anchor="end" fill="#475569" font-family="Consolas, monospace" font-size="11">{stats['updated']}</text>
</svg>
""",
)

# 6. TROPHIES & ACHIEVEMENTS CARD (Clean Vector Icons)
trophy_icon = '<path d="M-9 -9H9V-3C9 2 5 6 0 6C-5 6 -9 2 -9 -3V-9ZM-9 -6H-13C-13 -2 -11 0 -9 0M9 -6H13C13 -2 11 0 9 0M0 6V11M-6 11H6" stroke="#FBBF24" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'

write_svg(
    "trophies.svg",
    f"""
<svg width="1200" height="410" viewBox="0 0 1200 410" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="1200" height="410" rx="14" fill="#060D1A" stroke="#1E293B"/>

  <text x="32" y="44" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="20" letter-spacing="1">GITHUB ACHIEVEMENTS</text>

  <!-- YOLO -->
  <rect x="32" y="62" width="272" height="90" rx="10" fill="#091224" stroke="#1E293B"/>
  <circle cx="72" cy="107" r="22" fill="#0F172A" stroke="#2563EB" stroke-width="1.5"/>
  <path d="M74 96L65 109H72L70 118L79 105H72L74 96Z" stroke="#60A5FA" stroke-width="2" stroke-linejoin="round"/>
  <text x="108" y="102" fill="#FFFFFF" font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="700">YOLO</text>
  <text x="108" y="122" fill="#64748B" font-family="Consolas, monospace" font-size="12">Merged PR without review</text>

  <!-- Starstruck -->
  <rect x="320" y="62" width="272" height="90" rx="10" fill="#091224" stroke="#1E293B"/>
  <circle cx="360" cy="107" r="22" fill="#0F172A" stroke="#2563EB" stroke-width="1.5"/>
  <path d="M360 96L363 103L371 104L365 109L367 117L360 113L353 117L355 109L349 104L357 103L360 96Z" stroke="#60A5FA" stroke-width="1.8" stroke-linejoin="round"/>
  <text x="396" y="102" fill="#FFFFFF" font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="700">Starstruck</text>
  <text x="396" y="122" fill="#64748B" font-family="Consolas, monospace" font-size="12">Repo earned stars</text>

  <!-- Quickdraw -->
  <rect x="608" y="62" width="272" height="90" rx="10" fill="#091224" stroke="#1E293B"/>
  <circle cx="648" cy="107" r="22" fill="#0F172A" stroke="#2563EB" stroke-width="1.5"/>
  <circle cx="648" cy="108" r="9" stroke="#60A5FA" stroke-width="1.8"/>
  <path d="M648 103V108L652 110M645 96H651" stroke="#60A5FA" stroke-width="1.8" stroke-linecap="round"/>
  <text x="684" y="102" fill="#FFFFFF" font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="700">Quickdraw</text>
  <text x="684" y="122" fill="#64748B" font-family="Consolas, monospace" font-size="12">Closed issue/PR quickly</text>

  <!-- Pull Shark -->
  <rect x="896" y="62" width="272" height="90" rx="10" fill="#091224" stroke="#1E293B"/>
  <circle cx="936" cy="107" r="22" fill="#0F172A" stroke="#2563EB" stroke-width="1.5"/>
  <circle cx="931" cy="100" r="3" stroke="#60A5FA" stroke-width="1.8"/>
  <circle cx="931" cy="114" r="3" stroke="#60A5FA" stroke-width="1.8"/>
  <circle cx="942" cy="112" r="3" stroke="#60A5FA" stroke-width="1.8"/>
  <path d="M931 103V111M934 102C938 102 942 105 942 109" stroke="#60A5FA" stroke-width="1.8"/>
  <text x="972" y="102" fill="#FFFFFF" font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="700">Pull Shark</text>
  <text x="972" y="122" fill="#64748B" font-family="Consolas, monospace" font-size="12">Opened merged PRs</text>

  <text x="32" y="196" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="20" letter-spacing="1">TROPHIES &amp; MILESTONES</text>

  <!-- 6 Trophy Cards -->
  <rect x="32" y="214" width="176" height="162" rx="10" fill="#091224" stroke="#1E293B"/>
  <g transform="translate(120, 246)">{trophy_icon}</g>
  <text x="120" y="294" text-anchor="middle" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="28">8.5</text>
  <text x="120" y="316" text-anchor="middle" fill="#64748B" font-family="Consolas, monospace" font-size="11" font-weight="700">B.TECH CGPA</text>
  <text x="120" y="352" text-anchor="middle" fill="#3B82F6" font-family="Consolas, monospace" font-size="11" font-weight="700">DISTINCTION</text>

  <rect x="224" y="214" width="176" height="162" rx="10" fill="#091224" stroke="#1E293B"/>
  <g transform="translate(312, 246)">{trophy_icon}</g>
  <text x="312" y="294" text-anchor="middle" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="28">{stats['repos']}</text>
  <text x="312" y="316" text-anchor="middle" fill="#64748B" font-family="Consolas, monospace" font-size="11" font-weight="700">REPOSITORIES</text>
  <text x="312" y="352" text-anchor="middle" fill="#3B82F6" font-family="Consolas, monospace" font-size="11" font-weight="700">ACTIVE BUILDER</text>

  <rect x="416" y="214" width="176" height="162" rx="10" fill="#091224" stroke="#1E293B"/>
  <g transform="translate(504, 246)">{trophy_icon}</g>
  <text x="504" y="294" text-anchor="middle" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="28">{stats['total_contribs']}</text>
  <text x="504" y="316" text-anchor="middle" fill="#64748B" font-family="Consolas, monospace" font-size="11" font-weight="700">CONTRIBUTIONS</text>
  <text x="504" y="352" text-anchor="middle" fill="#3B82F6" font-family="Consolas, monospace" font-size="11" font-weight="700">LAST 12 MONTHS</text>

  <rect x="608" y="214" width="176" height="162" rx="10" fill="#091224" stroke="#1E293B"/>
  <g transform="translate(696, 246)">{trophy_icon}</g>
  <text x="696" y="294" text-anchor="middle" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="28">25%</text>
  <text x="696" y="316" text-anchor="middle" fill="#64748B" font-family="Consolas, monospace" font-size="11" font-weight="700">SQL SPEEDUP</text>
  <text x="696" y="352" text-anchor="middle" fill="#3B82F6" font-family="Consolas, monospace" font-size="11" font-weight="700">100K+ RECORDS</text>

  <rect x="800" y="214" width="176" height="162" rx="10" fill="#091224" stroke="#1E293B"/>
  <g transform="translate(888, 246)">{trophy_icon}</g>
  <text x="888" y="294" text-anchor="middle" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="28">{stats['longest_streak']}d</text>
  <text x="888" y="316" text-anchor="middle" fill="#64748B" font-family="Consolas, monospace" font-size="11" font-weight="700">LONGEST STREAK</text>
  <text x="888" y="352" text-anchor="middle" fill="#3B82F6" font-family="Consolas, monospace" font-size="11" font-weight="700">CONSISTENCY</text>

  <rect x="992" y="214" width="176" height="162" rx="10" fill="#091224" stroke="#1E293B"/>
  <g transform="translate(1080, 246)">{trophy_icon}</g>
  <text x="1080" y="294" text-anchor="middle" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="28">99%+</text>
  <text x="1080" y="316" text-anchor="middle" fill="#64748B" font-family="Consolas, monospace" font-size="11" font-weight="700">ETL ACCURACY</text>
  <text x="1080" y="352" text-anchor="middle" fill="#3B82F6" font-family="Consolas, monospace" font-size="11" font-weight="700">FINTECH DATA</text>

  <text x="1168" y="396" text-anchor="end" fill="#475569" font-family="Consolas, monospace" font-size="11">{stats['updated']}</text>
</svg>
""",
)
# 7. WRAPPED DARK-NAVY CONTRIBUTION SNAKE CARD
import re

snake_inner = ""
if os.path.exists("dist/snake.svg"):
    with open("dist/snake.svg", "r", encoding="utf-8") as sf:
        raw_snake = sf.read()
    # Extract inner SVG content (styles + animated elements)
    m = re.search(r"<svg[^>]*>(.*)</svg>", raw_snake, flags=re.DOTALL)
    if m:
        snake_inner = m.group(1)

write_svg(
    "snake-card.svg",
    f"""
<svg width="1200" height="255" viewBox="0 0 1200 255" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="1200" height="255" rx="14" fill="#060D1A" stroke="#1E293B"/>

  <!-- Card Header -->
  <text x="32" y="38" fill="#FFFFFF" font-family="Impact, Arial Black, sans-serif" font-size="20" letter-spacing="1.2">CONTRIBUTION SNAKE</text>
  <text x="1168" y="38" text-anchor="end" fill="#64748B" font-family="Consolas, monospace" font-size="13" font-weight="600">{stats['total_contribs']} contributions in the last year</text>

  <!-- Embedded Animated Snake Grid (scaled & centered to fill card width) -->
  <g transform="translate(32, 54) scale(1.29)">
    <svg width="880" height="125" viewBox="0 0 880 125" overflow="hidden">
      {snake_inner}
    </svg>
  </g>

  <!-- Bottom Legend -->
  <text x="1030" y="236" text-anchor="end" fill="#64748B" font-family="Consolas, monospace" font-size="11">Less</text>
  <rect x="1040" y="226" width="12" height="12" rx="2.5" fill="#0F172A" stroke="#1E293B" stroke-width="0.8"/>
  <rect x="1057" y="226" width="12" height="12" rx="2.5" fill="#1E3A8A"/>
  <rect x="1074" y="226" width="12" height="12" rx="2.5" fill="#1D4ED8"/>
  <rect x="1091" y="226" width="12" height="12" rx="2.5" fill="#2563EB"/>
  <rect x="1108" y="226" width="12" height="12" rx="2.5" fill="#38BDF8"/>
  <text x="1130" y="236" fill="#64748B" font-family="Consolas, monospace" font-size="11">More</text>
</svg>
""",
)
