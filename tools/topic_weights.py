import os, re, json, csv
from collections import Counter, defaultdict
from pathlib import Path
from analyze_papers import parse_questions, PAPERS

ROOT = Path(__file__).resolve().parent.parent
OUT = str(ROOT / "data")
os.makedirs(OUT, exist_ok=True)

# Exact section blocks read from the actual papers (1-based, inclusive).
SECTIONS = {
    "2022": [("GA",1,5),("ENGLISH",6,10),("MATH",11,30),("COMPUTER",31,45),
             ("GA",46,46),("ENGLISH",47,47),("REASONING",48,55),("GA",56,60),
             ("REASONING",61,62),("GA",63,64),("ENGLISH",65,65),("MATH",66,72),
             ("COMPUTER",73,76),("REASONING",77,79),("MATH",80,80)],
    "2023": [("MATH",1,20),("COMPUTER",21,35),("REASONING",36,45),("GA",46,55),
             ("ENGLISH",56,60),("MATH",61,68),("COMPUTER",69,72),("REASONING",73,77),
             ("GA",78,79),("ENGLISH",80,80)],
    "2024": [("COMPUTER",1,20),("GA",21,40),("ENGLISH",41,56),("APTITUDE",57,75),("MATH",76,100)],
    "2025": [("MATH",1,25),("COMPUTER",26,48),("APTITUDE",49,66),("GA",67,85),("ENGLISH",86,100)],
    "2026": [("MATH",1,30),("COMPUTER",31,55),("APTITUDE",56,70),("GA",71,90),("ENGLISH",91,100)],
}

def section_of(year, q):
    for sec, a, b in SECTIONS[year]:
        if a <= q <= b:
            return sec
    return "OTHER"

_PAT = {}
def has(t, *words):
    for w in words:
        p = _PAT.get(w)
        if p is None:
            p = re.compile(r"(?<![a-z0-9])" + re.escape(w) + r"(?![a-z0-9])")
            _PAT[w] = p
        if p.search(t):
            return True
    return False

def math_sub(t):
    if has(t,"probability","permutation","combination","handshake","arrangement","dice","coin","card","random variable","distribution"):
        return "Probability & Counting"
    if has(t,"sin","cos","tan","cot","sec","cosec","trigonometric","angle of elevation","inverse function","principal value"):
        return "Trigonometry"
    if has(t,"circle","ellipse","parabola","hyperbola","straight line","slope","line segment","mid-point","midpoint","focus","foci","eccentricity","latus","tangent","normal","coordinate","vertex","reflection","distance of the point","equidistant"):
        return "Coordinate Geometry"
    if has(t,"matrix","matrices","determinant","set","sets","relation","function","domain","range","power set"):
        return "Matrices & Sets"
    if has(t,"standard deviation","variance","correlation","regression","skewness","kurtosis","frequency distribution","mean","median","mode","average","statistics"):
        return "Statistics"
    if has(t,"binary","octal","hexadecimal","decimal number","2's complement","two's complement","bcd","ascii","boolean","logic gate","nand","nor","number system","divisible","remainder","hcf","lcm","unit digit"):
        return "Number System & Boolean"
    if has(t,"log","logarithm","progression","binomial","coefficient","expansion","series","term","sum of"):
        return "Algebra & Progressions"
    if has(t,"quadratic","equation","root","polynomial","factor","inequality","complex number","indices","surds"):
        return "Algebra"
    if has(t,"triangle","area","volume","perimeter","surface","radius","diameter","chord","arc","sector","segment","mensuration","cylinder","cone","sphere","cube","cuboid","height"):
        return "Geometry & Mensuration"
    if has(t,"limit","derivative","integral","differentiat","integration","maxima","minima","continuity"):
        return "Calculus"
    return "Math - Other"

def computer_sub(t):
    if has(t,"binary","octal","hexadecimal","decimal","2's complement","two's complement","bcd","ascii","unicode","ebcdic","floating point","floating-point","bit","byte","nibble","number system","data representation"):
        return "Data Representation & Binary"
    if has(t,"operating system","kernel","scheduling","round robin","fcfs","sjf","deadlock","process","thread","memory management","page","virtual memory","linux","unix","windows","multitasking","time sharing","rtos","real time"):
        return "Operating Systems"
    if has(t,"database","dbms","sql","primary key","normalization","record","table","data model","schema","rdbms"):
        return "DBMS"
    if has(t,"internet","url","http","html","browser","website","web","network","topology","lan","wan","protocol","email","isp","telnet","ftp","smtp","wamp","server","cloud"):
        return "Internet, Web & Networks"
    if has(t,"virus","worm","trojan","firewall","security","encryption","password","cyber","backup","bug","debug"):
        return "Security & Software"
    if has(t,"programming","language","compiler","interpreter","assembler","algorithm","flowchart","data structure","stack","queue","linked list","array","tree","sorting","searching","software","hardware","cpu","memory","cache","ram","rom","input","output","device","generation","information system","gantt","sdlc","agile","waterfall"):
        return "Computer Fundamentals"
    return "Computer - Other"

def aptitude_sub(t):
    if has(t,"series","analogy","coding","decoding","blood relation","direction","syllogism","conclusion","assumption","seating","arrangement","ranking","clock","calendar","day of the week","missing number","odd one out","figure","mirror","water image","paper folding","dice","venn","data sufficiency","statement","argument","cause","course of action","logical","alphabet","letter"):
        return "Reasoning"
    if has(t,"percentage","percent","profit","loss","discount","interest","time and work","work","pipe","cistern","speed","distance","train","boat","stream","mixture","alligation","partnership","average","ages","age","ratio","proportion","cost price","selling price","marked price","population","income","expenditure","saving","investment","salary","wages","men","days","efficiency","leak","tank","upstream","downstream","platform","pole","bridge","race","track","data interpretation","table","chart","graph","pie"):
        return "Arithmetic"
    return "Aptitude - Other"

def ga_sub(t):
    if has(t,"health","disease","vaccine","nutrition","vitamin","hospital","medical","infant","mortality","malnutrition","doctor","nurse","medicine","cancer","diabetes","obesity","mental","hygiene","sanitation","pmsby","insurance"):
        return "Health"
    if has(t,"business","finance","industry","economy","economic","bank","banking","gdp","budget","tax","gst","rbi","reserve bank","company","companies","entrepreneur","startup","e-commerce","c2c","b2b","trade","import","export","investment","bond","stock","market","profit","income","transport","rail","road","port","aviation","cabotage","supply chain"):
        return "Business, Finance & Industry"
    if has(t,"science","scientist","invention","discovery","space","isro","satellite","rocket","nasa","moon","mars","planet","sun","missile","nuclear","atomic","element","metal","gas","vapour","mantle","earth","geology","biology","organism","plant","animal","cell","energy","solar","climate","environment","pollution","technology","computer","ai","robot","nobel"):
        return "Science & Technology"
    if has(t,"constitution","parliament","president","prime minister","governor","supreme court","high court","election","amendment","article","lok sabha","rajya sabha","mla","mp","panchayat","governance","e-governance","scheme","yojana","cag","comptroller","policy","government","ministry","act","bill","law","rights","democracy"):
        return "Polity & Governance"
    if has(t,"history","culture","tradition","festival","dance","music","temple","unesco","heritage","painting","literature","author","poet","novel","jnanpith","religion","ancient","medieval","empire","dynasty","freedom","gandhi","nehru","battle","civilization"):
        return "Culture & History"
    if has(t,"river","mountain","state","capital","country","currency","geography","national park","wildlife","tiger","elephant","bird","forest","rainfall","monsoon","soil","crop","agriculture","mineral","population","census","city","district","karnataka","bengaluru","mysore","mysuru"):
        return "Geography & Environment"
    if has(t,"award","sports","cricket","olympic","film","current affairs","summit","g20","united nations","world bank","imf","nobel","bharat ratna","padma"):
        return "Awards, Sports & Current Affairs"
    return "GA - Other"

def english_sub(t):
    if has(t,"synonym","antonym","closest in meaning","opposite in meaning","idiom","phrase","one word","substitution","meaning of the word","spelling","nearly means","obfuscate","loquacious","blessing in disguise"):
        return "Vocabulary"
    if has(t,"passage","comprehension","main idea","according to the passage","author","paragraph"):
        return "Comprehension"
    if has(t,"grammar","sentence correction","passive","active","direct","indirect","preposition","article","conjunction","verb","noun","pronoun","adjective","adverb","tense","clause","error","improve","fill in the blank","arrange","jumbled","sentence","word order","form of the word"):
        return "Grammar & Usage"
    return "English - Other"

def sub_of(sec, t):
    if sec == "MATH": return math_sub(t)
    if sec == "COMPUTER": return computer_sub(t)
    if sec == "APTITUDE": return aptitude_sub(t)
    if sec == "GA": return ga_sub(t)
    if sec == "ENGLISH": return english_sub(t)
    return "Other"

def main():
    rows = []
    for paper in PAPERS:
        year = paper.split("-")[-1]
        maxq = 80 if year in ("2022","2023") else 100
        qs, missing = parse_questions(paper, maxq)
        for q in range(1, maxq+1):
            t = re.sub(r"\s+", " ", qs.get(q,"")).strip().lower()
            sec = section_of(year, q)
            sub = sub_of(sec, t)
            rows.append({"year":year,"qno":q,"section":sec,"sub":sub,"text":t[:300]})

    with open(os.path.join(OUT,"topic_weights.csv"),"w",newline="",encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["year","qno","section","sub","text"])
        w.writeheader(); w.writerows(rows)

    # summary matrices
    sec_counts = defaultdict(Counter)
    for r in rows:
        sec_counts[r["year"]][r["section"]] += 1
    print("=== SECTION COUNTS ===")
    for y in ["2022","2023","2024","2025","2026"]:
        print(y, dict(sec_counts[y]))

    print("\n=== 2024-2026 AVERAGE (marks per 100) ===")
    secs = ["MATH","COMPUTER","APTITUDE","GA","ENGLISH"]
    for s in secs:
        vals = [sec_counts[y][s] for y in ["2024","2025","2026"]]
        print(f"{s:10} {vals} avg={sum(vals)/3:.1f}")

    print("\n=== SUBTOPIC COUNTS 2024-2026 (3 papers, 300 Q) ===")
    bysec = defaultdict(Counter)
    for r in rows:
        if r["year"] in ("2024","2025","2026"):
            bysec[r["section"]][r["sub"]] += 1
    for s in secs:
        print(f"\n-- {s} --")
        for k,v in bysec[s].most_common():
            print(f"{k:35} {v}")

    print("\n=== SUBTOPIC COUNTS 2022-2023 (2 papers, 160 Q) ===")
    bysec2 = defaultdict(Counter)
    for r in rows:
        if r["year"] in ("2022","2023"):
            bysec2[r["section"]][r["sub"]] += 1
    for s in secs:
        print(f"\n-- {s} --")
        for k,v in bysec2[s].most_common():
            print(f"{k:35} {v}")

if __name__ == "__main__":
    main()
