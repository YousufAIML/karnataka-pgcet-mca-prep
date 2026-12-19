import os, re, glob, json, csv
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OCR = str(ROOT / "ocr")
OUT = str(ROOT / "data")
os.makedirs(OUT, exist_ok=True)

PAPERS = ["PGCET-MCA-2022", "PGCET-MCA-2023", "PGCET-MCA-2024", "PGCET-MCA-2025", "PGCET-MCA-2026"]
START_PAGE = {"PGCET-MCA-2022": 1, "PGCET-MCA-2023": 2, "PGCET-MCA-2024": 2, "PGCET-MCA-2025": 4, "PGCET-MCA-2026": 3}

def load_lines(paper):
    files = sorted(glob.glob(os.path.join(OCR, paper, "page-*.txt")))
    lines = []
    start = START_PAGE.get(paper, 1)
    for f in files:
        pg = int(re.search(r"page-(\d+)", f).group(1))
        if pg < start:
            continue
        with open(f, encoding="utf-8") as fh:
            for ln in fh:
                ln = ln.strip()
                if ln:
                    lines.append((pg, ln))
    return lines

def parse_questions(paper, maxq):
    lines = load_lines(paper)
    markers = []
    last = 0
    for idx, (pg, line) in enumerate(lines):
        m = re.match(r"^(\d{1,3})\s*[\.\)]\s*(.*)$", line)
        punctuated = bool(m)
        if not m:
            m = re.match(r"^(\d{1,3})\s*$", line)
            if not m:
                continue
        n = int(m.group(1))
        text = m.group(2) if punctuated else ""
        if n == 1 and last == 0:
            markers.append((n, idx, text)); last = 1
        elif last >= 1 and n > last and n <= last + 3 and n <= maxq and (punctuated or n == last + 1):
            markers.append((n, idx, text)); last = n
    questions = {}
    for i, (n, idx, text) in enumerate(markers):
        end = markers[i + 1][1] if i + 1 < len(markers) else len(lines)
        body = [text] + [ln for _, ln in lines[idx + 1:end]]
        questions[n] = "\n".join(body)
    # fill gaps using the tail of the previous question (after its last option line)
    for i in range(len(markers) - 1):
        n, idx, _ = markers[i]
        nxt = markers[i + 1][0]
        if nxt > n + 1:
            end = markers[i + 1][1]
            seg = [ln for _, ln in lines[idx + 1:end]]
            tail_start = 0
            for j, ln in enumerate(seg):
                if re.match(r"^\(?[1-4A-Da-d][\.\)]\s", ln) or re.match(r"^\((1|2|3|4|A|B|C|D)\)", ln):
                    tail_start = j + 1
            tail = seg[tail_start:]
            for k, miss in enumerate(range(n + 1, nxt)):
                questions[miss] = "\n".join(tail)
    missing = [i for i in range(1, maxq + 1) if i not in questions]
    return questions, missing

KW = {
"COMPUTER": ["computer","hardware","software","cpu","memory","ram","rom","cache","input device","output device","operating system","windows","linux","unix","ms office","microsoft word","excel","powerpoint","database","dbms","sql","primary key","normalization","network","topology","lan","wan","internet","protocol","http","html","url","browser","email","virus","firewall","binary","octal","hexadecimal","number system","algorithm","flowchart","data structure","stack","queue","linked list","tree","array","sorting","searching","programming","compiler","interpreter","high level language","assembly language","artificial intelligence","machine learning","cloud computing","cyber","encryption","e-commerce","e-governance","digital","gantt","tuckman","information system","utf","ascii","ebcdic","unicode","bcd","boolean","nor gate","logic gate","bit","byte","register","processor","peripheral","spreadsheet","presentation","word processor","query","primary memory","secondary memory","magnetic disk","pen drive","system call","api","open source","proprietary","debug","bug","testing","waterfall","agile","sdlc"],
"ENGLISH": ["synonym","antonym","closest in meaning","opposite in meaning","idiom","phrase","one word","substitution","fill in the blank","sentence correction","grammar","passive","active voice","direct speech","indirect speech","preposition","article","conjunction","verb","noun","pronoun","adjective","adverb","tense","spelling","comprehension","passage","para jumble","rearrange","clause","error","improve the sentence","appropriate word","meaning of the word","word which is","sentence","plural","singular","prefix","suffix","homophone","punctuation","capital letter","literature","author","poet","novel","play","character"],
"REASONING": ["series","analogy","coding","decoding","blood relation","direction","syllogism","conclusion","assumption","seating","arrangement","ranking","puzzle","clock","calendar","day of the week","missing number","odd one out","figure","mirror image","water image","paper folding","dice","venn diagram","input output","decision making","course of action","cause and effect","strong argument","weak argument","statement","reasoning","logical","sequence","pattern","alphabet","letter","number series","handshake","age","ages"],
"MATH": ["quadratic","equation","root","matrix","matrices","determinant","logarithm","log","progression","binomial","coefficient","permutation","combination","probability","set","function","trigonometric","sin","cos","tan","cot","sec","cosec","angle","triangle","circle","ellipse","parabola","hyperbola","straight line","slope","vector","integral","derivative","limit","differentiat","integration","complex number","inequality","boolean","gate","latus rectum","eccentricity","tangent","normal","mensuration","geometry","coordinate","domain","range","inverse","polynomial","factor","hcf","lcm","divisib","remainder","unit digit","power set","relation","binary addition","binary","octal","hexadecimal","decimal number","base","modulus","argument","arithmetic progression","geometric progression","sum of","term","expansion","ascending","descending","slope","area","volume","perimeter","surface","height","radius","diameter","chord","arc","sector","segment","centroid","orthocentre","circumcentre","incentre","eccentricity","directrix","focus","foci","vertex","axis","asymptote","continuity","maxima","minima","absolute value","floor","ceiling","fraction","numerator","denominator","square root","cube root","indices","surds","ratio","proportion"],
"QUANT": ["percentage","percent","profit","loss","discount","simple interest","compound interest","interest","time and work","work","pipe","cistern","speed","distance","train","boat","stream","mixture","alligation","partnership","average","ages","age","number","numbers","fraction","decimal","simplification","approximation","data interpretation","table","chart","graph","pie chart","bar graph","line graph","cost price","selling price","marked price","successive","installment","population","income","expenditure","saving","investment","salary","wages","men","days","hours","efficiency","leak","tank","relative speed","upstream","downstream","overtake","platform","pole","bridge","race","circular track","clock","calendar","ratio","proportion","mixture","allegation","average","mean","median","mode","standard deviation","variance","quartile","percentile"],
"GK": ["history","freedom","gandhi","nehru","dynasty","empire","battle","constitution","article","parliament","president","prime minister","governor","supreme court","high court","election","amendment","rbi","reserve bank","bank","economy","gdp","budget","tax","agriculture","crop","mineral","river","mountain","state","capital","country","currency","award","nobel","bharat ratna","padma","sports","cricket","olympic","film","dance","festival","temple","unesco","karnataka","bengaluru","bangalore","mysore","mysuru","current affairs","summit","g20","united nations","world bank","imf","scheme","yojana","census","population","national park","wildlife","tiger","elephant","bird","language","religion","culture","tradition","painting","music","theatre","newspaper","book","magazine","space","isro","satellite","rocket","nasa","moon","mars","sun","planet","scientist","invention","discovery","disease","health","vaccine","nutrition","education","university","college","institute","industry","company","business","trade","import","export","poverty","unemployment","human rights","environment","climate","pollution","energy","solar","nuclear","dam","irrigation","transport","railway","airport","port","city","district","taluk","village","panchayat","lok sabha","rajya sabha","mla","mp","cm","chief minister"],
}

def classify(text):
    t = text.lower()
    # explicit subject markers
    scores = {}
    for cat, kws in KW.items():
        s = 0
        for kw in kws:
            if kw in t:
                # longer keywords weigh more
                s += 1 + min(len(kw) / 12.0, 2.0)
        scores[cat] = s
    # English questions often start with instruction words
    if re.search(r"(choose|pick|select|mark|identify)\s+(the|out|one|correct|word|pair|meaning|sentence)", t):
        scores["ENGLISH"] += 3
    if "passage" in t or "comprehension" in t:
        scores["ENGLISH"] += 5
    if re.search(r"(statement|conclusion|assumption|argument)s?\b", t) and "question" not in t[:20]:
        scores["REASONING"] += 2
    if re.search(r"\b(1|2|3|4)\b", t) and ("series" in t or "analogy" in t):
        scores["REASONING"] += 2
    # math symbols / equations
    if re.search(r"[=√∫∑π]|\bx\s*[²^]|\b\d+\s*[+\-*/]\s*\d+", t):
        scores["MATH"] += 1.5
    if "probability" in t or "permutation" in t or "combination" in t:
        scores["MATH"] += 2
    if "binary" in t or "boolean" in t or "gate" in t:
        scores["COMPUTER"] += 1
    if "computer" in t:
        scores["COMPUTER"] += 3
    if "karnataka" in t or "india" in t:
        scores["GK"] += 1
    # choose max, prefer computer/english when strong
    best = max(scores, key=scores.get)
    if scores[best] == 0:
        return "OTHER", scores
    return best, scores

def subcat_math(text):
    t = text.lower()
    if any(k in t for k in ["probability","permutation","combination","arrangement","handshake","dice","coin","card"]):
        return "Probability & Counting"
    if any(k in t for k in ["matrix","matrices","determinant"]):
        return "Matrices"
    if any(k in t for k in ["set","relation","function","domain","range","power set"]):
        return "Sets & Functions"
    if any(k in t for k in ["sin","cos","tan","cot","sec","cosec","trigonometric","angle","height and distance"]):
        return "Trigonometry"
    if any(k in t for k in ["circle","ellipse","parabola","hyperbola","straight line","slope","point","line segment","focus","foci","eccentricity","latus","tangent","normal","coordinate","vertex"]):
        return "Coordinate Geometry"
    if any(k in t for k in ["triangle","area","volume","perimeter","surface","radius","diameter","chord","arc","sector","segment","mensuration","cylinder","cone","sphere","cube","cuboid"]):
        return "Geometry & Mensuration"
    if any(k in t for k in ["integral","derivative","limit","differentiat","integration","maxima","minima","continuity"]):
        return "Calculus"
    if any(k in t for k in ["log","logarithm","progression","binomial","coefficient","expansion","series","term","sum of"]):
        return "Algebra & Progressions"
    if any(k in t for k in ["quadratic","equation","root","polynomial","factor","inequality","complex number","inverse"]):
        return "Algebra"
    if any(k in t for k in ["binary","boolean","gate","octal","hexadecimal","number system","bit","byte","remainder","unit digit","divisib","hcf","lcm","decimal"]):
        return "Number System & Boolean"
    return "Math - Other"

def subcat_quant(text):
    t = text.lower()
    if any(k in t for k in ["profit","loss","discount","cost price","selling price","marked price"]):
        return "Profit & Loss"
    if any(k in t for k in ["interest","installment","investment"]):
        return "Interest"
    if any(k in t for k in ["time and work","work","pipe","cistern","efficiency","men","days","leak","tank"]):
        return "Time & Work"
    if any(k in t for k in ["speed","distance","train","boat","stream","upstream","downstream","platform","pole","bridge","race","track","overtake"]):
        return "Speed & Distance"
    if any(k in t for k in ["average","mean","median","mode"]):
        return "Averages"
    if any(k in t for k in ["ratio","proportion","partnership","mixture","alligation"]):
        return "Ratio & Mixture"
    if any(k in t for k in ["percentage","percent","population","income","expenditure","saving"]):
        return "Percentage"
    if any(k in t for k in ["table","chart","graph","data interpretation","pie"]):
        return "Data Interpretation"
    if any(k in t for k in ["age","ages"]):
        return "Ages"
    return "Arithmetic - Other"

def main():
    all_rows = []
    summary = {}
    for paper in PAPERS:
        maxq = 80 if paper.endswith(("2022","2023")) else 100
        qs, missing = parse_questions(paper, maxq)
        year = paper.split("-")[-1]
        counts = Counter()
        rows = []
        for n in range(1, maxq+1):
            text = qs.get(n, "")
            cat, scores = classify(text)
            sub = ""
            if cat == "MATH":
                sub = subcat_math(text)
            elif cat == "QUANT":
                sub = subcat_quant(text)
            counts[cat] += 1
            rows.append({"year":year,"qno":n,"category":cat,"subcategory":sub,"text":re.sub(r"\s+"," ",text)[:400]})
        all_rows.extend(rows)
        summary[year] = {"parsed":len(qs),"missing":missing,"counts":dict(counts)}
        print(f"=== {year}: parsed {len(qs)}/{maxq}, missing {missing} ===")
        print(dict(counts))
    with open(os.path.join(OUT,"questions_v2.csv"),"w",newline="",encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["year","qno","category","subcategory","text"])
        w.writeheader(); w.writerows(all_rows)
    with open(os.path.join(OUT,"summary.json"),"w",encoding="utf-8") as f:
        json.dump(summary,f,indent=2,ensure_ascii=False)
    print("wrote", os.path.join(OUT,"questions_v2.csv"))

if __name__ == "__main__":
    main()
