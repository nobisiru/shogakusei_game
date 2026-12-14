"""STEP deterministic Japanese reflection analysis. No network, no paid AI.
Heuristic evidence, not a psychological assessment. Input is transcribed text only.
"""
import re
import json
import unicodedata

ROSTER = [["conan","江戸川コナン","観察・原因分析","結果だけじゃなく、その直前に何が起きていたのか思い出してみよう。そこに手がかりがあるかもしれないよ。","探偵"],["ran","毛利蘭","空手・気持ち・共感","本番で緊張することもあるよね。練習の時と比べて、どんな時に気持ちが変わったのかな？","空手部"],["makoto","京極真","空手・技能向上","自分の課題に気づくことは大切です。技を出そうと思った瞬間の状況を思い出してみてください。","空手"],["ai","灰原哀","仮説・検証","その理由はまだ仮説かもしれないわね。次に何を確かめれば、そう言えるのかしら？","科学研究"],["yusaku","工藤優作","語彙・文章・表現","「試行錯誤（しこうさくご）」は、方法を試しながら答えを探すことだよ。君の経験に当てはまるかな？","推理小説家"],["agasa","阿笠博士","工夫・改善","今までとは違う方法を一つ考えてみるとしたら、何ができそうかな？","発明家"],["heiji","服部平次","別の可能性","その理由だけやろか？ ほかにも考えられることを一つ探してみようや。","高校生探偵"],["mitsuhiko","円谷光彦","知識・調査","まだ分からないことは何でしょう？ 調べる方法も一つ考えてみませんか。","少年探偵団"],["ayumi","吉田歩美","友情・共感","自分はどんな気持ちだった？ 相手の気持ちも、分かる範囲で考えてみようよ。","少年探偵団"],["sonoko","鈴木園子","自己表現・自信","できなかったことだけじゃなくて、自分で気に入っているところも教えてよ！","蘭の親友"],["shukichi","羽田秀吉","戦略・選択肢","次の一手を考えるなら、どんな選択肢があるかな？ まず一つ試してみよう。","棋士"],["kogoro","毛利小五郎","実体験・基本の確認","おっと、できたことまで忘れちゃいけねえぞ。今日の練習で前よりよくなったところはどこだ？","元刑事・探偵"],["eri","妃英理","根拠・論理的説明","結論と、その理由を分けて考えてみましょう。そう判断した根拠を一つ挙げられるかしら？","弁護士"],["yukiko","工藤有希子","伝え方・表現の工夫","その場面が目に浮かぶように、動きや気持ちを一つ付け加えてみたらどうかしら？","元女優"],["kazuha","遠山和葉","合気道・姿勢・仲間","力が入っとる時と抜けとる時、動きはどう違ったん？ 自分で気づいたことを書いてみてな。","合気道の経験"],["sera","世良真純","観察・矛盾の発見","ボクなら二つの場面を比べてみるな。うまくいった時とそうでない時、何が違った？","高校生探偵"],["amuro","安室透","準備・段取り","本番に入る前の準備を振り返ってみませんか。次回、一つ変えるとしたら何でしょう？","探偵・公安警察官"],["akai","赤井秀一","集中・冷静な判断","一度にすべてを考える必要はない。次の場面で何に意識を向けるか、一つ決めてみてはどうだ。","FBI捜査官"],["takagi","高木渉","報告・事実の整理","まず、起きた順番に整理してみましょう。最初に何が起きたか、覚えていますか？","刑事"],["sato","佐藤美和子","判断・勇気・行動","迷った瞬間があったのね。その時に選べた行動は、ほかにもあったかな？","刑事"],["megure","目暮十三","安全・状況整理","まずは状況を整理することだ。無理をせず、先生に確認したいことはあるかな？","警部"],["shiratori","白鳥任三郎","知識・丁寧な説明","「具体的」という言葉を意識してみてはどうですか。どんな場面だったのか、一例を添えると伝わりやすいですよ。","警部"],["chiba","千葉和伸","趣味・探究・継続","好きなことを調べると、意外な発見がありますよね。今日もっと知りたいと思ったことは何ですか？","刑事・特撮好き"],["naeko","三池苗子","交通安全・周囲への注意","自分だけでなく周りの様子にも目を向けてみてね。どんなことに気づいたかな？","交通課警察官"],["yumi","宮本由美","気分転換・人間関係","考えすぎて疲れたなら、ちょっと休むのもありよ。気持ちが落ち着く方法は何かある？","交通課警察官"],["kobayashi","小林澄子","学習・説明・振り返り","自分が先生になったつもりで、今日分かったことを一つ説明してみましょう。","小学校教師"],["azusa","榎本梓","日常生活・丁寧な作業","作業の順番を振り返ってみましょうか。次はどんな工夫をすると進めやすくなるかな？","喫茶店店員"],["yoko","沖野ヨーコ","発表・表現・本番","発表する時に、相手に一番伝えたいことは何かな？ その一つを大切にしてみてね。","芸能活動"],["genta","小嶋元太","行動・協力・素直な発見","一人で難しかったら、仲間に聞いてみるのもいいよな！ 誰に何を聞いてみたい？","少年探偵団"],["kid","怪盗キッド","発想転換・見せ方","同じ方法でうまくいかなければ、見方を変えてみるのも一手。別のやり方を一つ考えてみようか。","奇術・変装"]]
KEYWORDS = [["yusaku","四字熟語|ことわざ|語彙|言葉|言い回し|文章|表現|書き方"],["yukiko","演技|演劇|場面描写|声色|話し方"],["eri","根拠|反論|結論|説明の理由|意見の違い"],["ai","仮説|検証|実験|データ|測定"],["kazuha","合気道|重心|姿勢|力み|力が入"],["ran","緊張|不安|怖かった|ドキドキ"],["sera","比較|違い|矛盾|見比べ"],["amuro","準備|段取り|手順|忘れ物|計画"],["akai","集中|冷静|注意がそれ|意識が向"],["takagi","順番|時系列|報告|何が先"],["sato","迷った|勇気|決断|判断"],["megure","けが|怪我|危険|安全|痛み"],["shiratori","具体的|抽象的|例を|説明不足"],["chiba","特撮|趣味|コレクション|収集"],["naeko","交通|道路|横断歩道|自転車|周囲"],["yumi","疲れ|休憩|休みたい|気分転換"],["kobayashi","算数|国語|宿題|授業|復習|勉強"],["azusa","料理|片付け|掃除|家事|お菓子"],["yoko","発表|歌|舞台|演奏|聴衆"],["genta","協力|助けを|仲間と|教えてもら"],["kid","発想|別の方法|新しいやり方|見方を変"],["shukichi","将棋|戦略|作戦|次の一手|選択肢"],["heiji","ほかの理由|別の原因|可能性"],["agasa","工夫|改善|発明|作り方|仕組み"],["mitsuhiko","調べ|疑問|知りたい|研究"],["ayumi","友達|友情|仲直り|相手の気持ち"],["sonoko","自信|恥ずかしい|得意|自分らし"],["kogoro","できたこと|前より|成功|基本"],["makoto","空手|組み手|蹴り|突き|型|技"],["conan","原因|なぜ|理由|できなかった|出なかった"]]
CHARACTERS = {r[0]: (r[1], r[2], r[3]) for r in ROSTER}
PROFILES = {
    "conan": ("cause", "scene"), "ran": ("feeling", "cause"),
    "makoto": ("action", "detail", "cause"), "ai": ("verify", "cause"),
    "yusaku": ("language",), "agasa": ("action", "detail"),
    "heiji": ("cause", "compare"), "mitsuhiko": ("verify", "scene"),
    "ayumi": ("feeling",), "sonoko": ("success", "language"),
    "shukichi": ("action", "verify"), "kogoro": ("success", "scene"),
    "eri": ("cause", "detail"), "yukiko": ("language", "scene"),
    "kazuha": ("detail", "action"), "sera": ("compare", "cause"),
    "amuro": ("detail", "action"), "akai": ("action", "feeling"),
    "takagi": ("scene", "detail"), "sato": ("action", "feeling"),
    "megure": ("safety",), "shiratori": ("detail", "language"),
    "chiba": ("verify", "success"), "naeko": ("safety", "scene"),
    "yumi": ("feeling",), "kobayashi": ("verify", "detail"),
    "azusa": ("action", "detail"), "yoko": ("feeling", "language"),
    "genta": ("action", "feeling"), "kid": ("action", "compare")
}
LABELS = {"scene":"出来事","success":"できたこと","problem":"課題","feeling":"気持ち・自分の状態","cause":"理由","action":"次の行動","detail":"行動の具体性","verify":"振り返り・検証","compare":"比較","language":"言葉の表現","safety":"安全"}
PATTERNS = {
    "success": r"できた|出せた|成功した|うまくいった|分かった|上達した|できるようにな",
    "problem": r"できなかった|出なかった|出せなかった|うまくいかな|失敗|苦手|間違え|難しかった|忘れた|負けた",
    "feeling": r"緊張|不安|嬉し|悔し|怖|楽しかった|焦り|焦っ|恥ずかし|集中|気持ち",
    "cause": r"からだ|からです|ためだ|ためです|せいで|ので|が原因|緊張して|焦って|集中して|忘れて|思い込んで|理由は",
    "action": r"次は|次回|今度は|これから|明日は|次の練習|次に|次の日",
    "detail": r"回ずつ|[0-9]+回|[0-9]+分|毎日|毎回|練習前|練習後|最初に|一つずつ|声に出|相手の動きを見|距離を|確認して|手順",
    "verify": r"前回|前より|前と比べ|試した結果|確かめた|確認できた|比較した|測った",
    "compare": r"と比べ|違いは|一方|比較|いつもより",
    "language": r"言い回し|語彙|表現|四字熟語|言葉に|書き方",
    "safety": r"けが|怪我|危険|痛み|頭を打|自傷|死にたい|消えたい|いじめ"
}
VOCAB = {
    "feeling": ("平常心","へいじょうしん","いつもと変わらない落ち着いた心。", r"緊張|焦"),
    "cause": ("因果関係","いんがかんけい","原因と、それによって起きた結果のつながり。",r"原因|理由|から|ので"),
    "action": ("試行錯誤","しこうさくご","いろいろな方法を試して、よりよい方法を探すこと。",r"試|工夫|練習|方法"),
    "detail": ("具体的","ぐたいてき","何をするか、はっきり分かること。",r"次は|次回|頑張"),
    "verify": ("検証","けんしょう","考えが正しいかどうか、実際に確かめること。",r"試|比べ|確認|前回|実験"),
    "success": ("着実","ちゃくじつ","一歩ずつ確実に進むこと。",r"できた|前より|練習"),
    "compare": ("共通点","きょうつうてん","二つ以上のことに同じようにある特徴。",r"比べ|違|比較"),
    "language": ("具体例","ぐたいれい","考えを分かりやすくする実際の例。",r"表現|言葉|説明|文章")
}
QUESTIONS = {
    "scene":"いつ、どんな場面で起きたことか、一つ思い出してみよう。",
    "success":"うまくいったことがあるなら、どんな工夫が役立ったと思う？",
    "cause":"その直前に、どんなことが起きていた？ 理由を一つ考えてみよう。",
    "feeling":"そのとき、どんな気持ちだった？ 思い出せることだけで大丈夫。",
    "action":"次に同じ場面が来たら、何を一つ変えてみたい？",
    "detail":"次に試すことを、いつ・何をするか分かるように一つ考えてみよう。",
    "verify":"次に試したとき、うまくいったかどうかを何で確かめよう？",
    "compare":"うまくいった時とそうでない時、何が違ったか一つ比べてみよう。",
    "language":"読んだ人が場面を思い浮かべられるように、動きや気持ちを一つ付け足してみよう。"
}
STYLE = {
    "conan":("手がかりを一つ探してみよう。","その直前には何があった？"),
    "makoto":("気づきを次の練習につなげたいですね。","次の練習では、何を意識するか一つ決められますか？"),
    "ran":("自分の気持ちも大切にしてね。","そのときの気持ちをもう少し思い出せるかな？"),
    "ai":("事実と考えを分けてみましょう。","次に何を確かめれば分かるかしら？"),
    "eri":("理由を整理してみましょう。","そう考えた根拠は何かしら？"),
    "heiji":("別の見方もあるかもしれへんな。","ほかに考えられる理由はある？"),
    "amuro":("準備を見直すのも一つの方法ですね。","次回の準備で何を一つ変えたいですか？")
}

def normalize(value):
    return unicodedata.normalize("NFKC", str(value or ""))[:5000]

def split_content(body):
    # Ignore standard worksheet labels, but keep text after them.
    lines = []
    for line in re.split(r"[\n。！？]+", body):
        line = re.sub(r"^\s*[0-9①②③④⑤⑥⑦⑧⑨.、)\s-]*", "", line)
        line = re.sub(r"^(課題|出来たこと|できたこと|出来なかったこと|できなかったこと|先生に指導されたこと|先生の指導|自分で気づいたこと|気づいたこと)\s*[:：]\s*", "", line)
        line = line.strip()
        if line and line.lower() not in ("no","なし","特になし","不明","わからない","分からない"):
            lines.append(line)
    return lines

def analyze(category, title, body, history=None):
    category,title,body = map(normalize,(category,title,body))
    history = history if isinstance(history,list) else []
    lines = split_content(body)
    content = "\n".join(lines)
    if not content:
        return {"character":None,"comment":"","reason":"写真の文字はまだ読み取れません。内容を入力すると分析できます。","mode":"needs_text","evidence":{},"focus":None,"word":None}
    evidence = {"scene": lines[0]}
    for tag,pattern in PATTERNS.items():
        for line in lines:
            if re.search(pattern,line):
                if tag=="success" and re.search(PATTERNS["problem"],line):
                    continue
                evidence[tag]=line
                break
    # Generic goal words alone do not count as concrete action.
    next_lines=[l for l in lines if re.search(PATTERNS["action"],l)]
    concrete=next((l for l in next_lines if re.search(PATTERNS["detail"],l)),None)
    if concrete: evidence["detail"]=concrete
    else: evidence.pop("detail",None)
    if "safety" in evidence:
        serious=bool(re.search(r"自傷|死にたい|消えたい|いじめ",content))
        msg=("一人で抱え込まなくて大丈夫。今のことを信頼できる大人に話してね。"
             if serious else "痛みや危険があるときは無理をせず、保護者や先生に相談してね。")
        return {"character":"megure","comment":msg,"reason":"安全を最優先","mode":"python","evidence":evidence,"focus":"safety","word":None}
    previous=next((h for h in history if isinstance(h,dict) and h.get("category")==category and h.get("body")),None)
    previous_goal=""
    if previous:
        previous_goal=next((l for l in split_content(normalize(previous.get("body"))) if re.search(PATTERNS["action"],l)),"")
    explicit_language="language" in evidence
    if explicit_language: focus="language"
    elif previous_goal and "verify" not in evidence: focus="verify"
    elif "problem" in evidence and "cause" not in evidence: focus="cause"
    elif "problem" in evidence and "action" not in evidence: focus="action"
    elif "action" in evidence and "detail" not in evidence: focus="detail"
    elif "action" in evidence and "verify" not in evidence: focus="verify"
    elif "success" in evidence: focus="success"
    elif "feeling" in evidence: focus="feeling"
    elif "compare" in evidence: focus="compare"
    else: focus="scene"
    scores={}
    for cid,pattern in KEYWORDS:
        score=0
        hits=set(re.findall(pattern,content))
        score+=min(3,len(hits))*3
        if re.search(pattern,title): score+=2
        if focus in PROFILES[cid]: score+=7 if PROFILES[cid][0]==focus else 5
        if category=="空手" and cid in ("makoto","ran","kazuha"): score+=4
        if category=="勉強" and cid in ("kobayashi","mitsuhiko"): score+=3
        if category=="学校生活" and cid in ("ayumi","kobayashi"): score+=2
        if previous and previous.get("character")==cid: score-=1
        scores[cid]=score
    # Never pick a less relevant mentor merely to fill the collection.
    candidates=[cid for cid in scores if focus in PROFILES[cid]]
    cid=max(candidates or list(scores),key=lambda k:scores[k])
    # Quote only a short actual sentence; never invent a fact or claim OCR.
    anchor=(evidence.get("success") or evidence.get("cause") or evidence.get("problem") or lines[0])[:70]
    if "success" in evidence: opening="「"+anchor+"」と、できたことを振り返っているね。"
    else: opening="「"+anchor+"」という記録が、考える手がかりになりそうだね。"
    q=QUESTIONS[focus]
    if focus=="verify" and previous_goal:
        q="前のノートには「"+previous_goal[:60]+"」とあったね。今回は試せたか、結果を思い出せるかな？"
    elif cid in STYLE and focus==PROFILES[cid][0]:
        q=STYLE[cid][1]
    elif cid=="makoto" and focus=="detail":
        q="次の練習では、どんな場面で何を意識するか、一つ決められますか？"
    elif cid=="yusaku" and focus=="language":
        q="その場面が伝わるように、動きや気持ちを表す言葉を一つ選んでみようか。"
    elif cid=="kogoro" and focus=="success":
        q="できた理由も忘れちゃいけねえぞ。何が役に立ったと思う？"
    word=None
    # Offer only a relevant word not already used or introduced recently.
    for tag in [focus,"feeling","cause","action","success","language"]:
        if tag not in VOCAB: continue
        term,reading,meaning,pattern=VOCAB[tag]
        if re.search(pattern,content) and term not in content and not any(isinstance(h,dict) and isinstance(h.get("analysis"),dict) and (h["analysis"].get("word") or {}).get("term")==term for h in history[:5]):
            word={"term":term,"reading":reading,"meaning":meaning}
            break
    return {"character":cid,"comment":opening+"\n\n"+q,"reason":LABELS[focus]+"を深めるため","mode":"python","evidence":evidence,"focus":focus,"word":word,"scores":scores,"previous_goal":previous_goal}

def analyze_json(payload):
    p=json.loads(payload)
    return json.dumps(analyze(p.get("category"),p.get("title"),p.get("body"),p.get("history")),ensure_ascii=False)

def selftest():
    assert len(CHARACTERS)==30 and set(CHARACTERS)==set(PROFILES)
    assert analyze("空手","練習","")["mode"]=="needs_text"
    assert analyze("空手","練習","蹴りが出なかった。")["focus"]=="cause"
    assert analyze("空手","練習","蹴りが出なかった。緊張して手に集中していた。次は頑張りたい。")["focus"]=="detail"
    assert analyze("学校生活","日記","いじめにあった。")["character"]=="megure"
    assert analyze("勉強","算数","宿題ができた。")["focus"]=="success"
    assert analyze("勉強","国語","言い回しを工夫したい。")["character"] in ("yusaku","yukiko","shiratori","sonoko","yoko")
    assert analyze("空手","練習","蹴りが出なかった。", [{"category":"空手","body":"次は相手の動きを見る。"}])["focus"]=="verify"
    return 8

if __name__=="__main__":
    print("STEP selftest:",selftest())
