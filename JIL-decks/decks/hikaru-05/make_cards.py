import json, sys
OUT = "/home/user/Adrian-Tejada-/JIL-decks/decks/hikaru-05/cards.json"
cards = []

def C(target, kind, t, reading, meaning, sentence, translation, note, wm, wb, we, sm, sb, se,
      line=None, word=None, cut=None, vfront=None, ven=None, forms=None):
    c = {"target": target, "kind": kind, "sentence": sentence}
    if t is not None: c["t"] = t
    if forms: c["video_forms"] = forms
    if line:
        c["video_line"] = line; c["video_word"] = word or target
    if cut:
        c["video_cut"] = list(cut); c["video_front"] = vfront; c["video_en"] = ven; c["front"] = "video"
    c.update({"reading": reading, "meaning": meaning, "translation": translation, "note": note,
              "wm": wm, "wb": wb, "we": we, "sm": sm, "sb": sb, "se": se})
    cards.append(c)

C("身長", "word", 13, "しんちょう", "height (of a person)", "最近、身長測ったら伸びとったわ。", "I measured my height recently and I'd grown.", "とった = ていた (Kansai).",
  ["height (of a person)", "身長が伸びる = to get taller."], ["身：body", "長：long", "Whole: body length."], ["height", "how tall", "stature"],
  ["They grew a bit since last time.", "Talking about getting measured."], ["最近、：recently", "身長測ったら：when I measured my height", "伸びとったわ。：I'd grown (Kansai)", "Whole: I measured my height recently and I'd grown."],
  ["I measured my height recently and I'd grown.", "Turns out I got taller.", "I checked my height and I've grown."],
  line="例えば身長伸びないよとかね。", cut=("例えば身長", "とかね"), vfront="例えば、身長伸びないよ、とかね。", ven="Like, \"you won't get any taller.\"")

C("あるっちゃある", "chunk", 25, "", "there is, sort of", "悩みはあるっちゃあるけど、大したことないで。", "I've got worries, sort of, but nothing big.", "〜っちゃ〜 = I mean, it is (…), if you put it that way.",
  ["there is, sort of; I guess there is", "Pattern: XっちゃX = 'I guess it is X'. 好きっちゃ好き = I sort of like it."], ["ある：there is", "っちゃ：if you say (casual といえば)", "ある：there is", "Whole: if you say there is, there is."],
  ["kind of", "I guess so", "sort of"], ["They do have worries, but they're small.", "Answering 'anything bothering you?'"],
  ["悩みは：worries", "あるっちゃあるけど、：there are, sort of, but", "大したことないで。：it's nothing big (Kansai)", "Whole: I've got worries, sort of, but nothing big."],
  ["I've got worries, sort of, but nothing big.", "I guess I have some worries, nothing serious.", "There are a few, but it's no big deal."],
  line="あるっちゃあるな。", cut=("あるっちゃあるな", "あるっちゃあるな"), vfront="あるっちゃあるな。", ven="I guess there is, sort of.")

C("周りの目を気にする", "chunk", 26, "まわりのめをきにする", "to worry what others think", "周りの目を気にしてたら、何もできへんで。", "If you worry what others think, you can't do anything.", "できへん = できない (Kansai).",
  ["to worry about how others see you", "周りの目 = the eyes of people around you."], ["周り：people around", "の目：'s eyes", "を気にする：to worry about", "Whole: to worry about the eyes around you."],
  ["care what people think", "be self-conscious", "worry about appearances"], ["Advice to stop being held back by others' opinions.", "Encouraging a friend."],
  ["周りの目を気にしてたら、：if you worry what others think", "何もできへんで。：you can't do anything (Kansai)", "Whole: if you worry what others think, you can't do anything."],
  ["If you worry what others think, you can't do anything.", "Caring what people think will hold you back.", "You'll never do anything if you worry about others."],
  line="周りの目を気にするのをやめろっていう。", word="周りの目を気にする", cut=("周りの目を気にする", "やめろっていう"), vfront="周りの目を気にするのをやめろっていう。", ven="Stop worrying what other people think.")

C("親友", "word", 36, "しんゆう", "best friend", "あいつは小学校からの親友やねん。", "He's been my best friend since primary school.", "やねん = なんだ (Kansai).",
  ["best friend, close friend", "Closer than 友達."], ["親：close, intimate", "友：friend", "Whole: close friend."], ["best friend", "close friend", "bestie"],
  ["They've known this friend since they were little.", "Introducing a friend."], ["あいつは：he", "小学校からの：since primary school", "親友やねん。：is my best friend (Kansai)", "Whole: he's been my best friend since primary school."],
  ["He's been my best friend since primary school.", "We've been best mates since primary school.", "He's my oldest close friend."],
  line="俺の親友が卓球に入りたいっていう…")

C("卓球", "word", 36, "たっきゅう", "table tennis", "昼休みに友達と卓球しとった。", "I used to play table tennis with friends at lunch.", "",
  ["table tennis, ping pong", "卓球部 = table tennis club."], ["卓：table", "球：ball", "Whole: table ball."], ["table tennis", "ping pong", "ping-pong"],
  ["They played it at school with friends.", "School memories."], ["昼休みに：at lunch break", "友達と：with friends", "卓球しとった。：used to play table tennis (Kansai)", "Whole: I used to play table tennis with friends at lunch."],
  ["I used to play table tennis with friends at lunch.", "We played ping pong at lunchtime.", "Lunch breaks were table tennis time."],
  line="俺の親友が卓球に入りたいっていう…", cut=("俺の親友が卓球", "入りたいっていう"), vfront="俺の親友が卓球に入りたいっていう…", ven="My best friend wanted to join table tennis...")

C("女遊び", "word", 53, "おんなあそび", "playing around with women", "あいつ、最近女遊びばっかりしとるな。", "He's been doing nothing but playing around with girls lately.", "",
  ["playing around with women, womanising", "Casual dating with lots of people. Hikaru jokes about it."], ["女：women", "遊び：play", "Whole: playing with women."], ["womanising", "playing the field", "chasing girls"],
  ["A friend keeps chasing girls.", "Teasing a friend."], ["あいつ、：that guy", "最近：lately", "女遊びばっかり：nothing but chasing girls", "しとるな。：is doing (Kansai)", "Whole: he's been doing nothing but playing around with girls lately."],
  ["He's been doing nothing but playing around with girls lately.", "He's always chasing girls these days.", "All he does lately is play the field."],
  line="もっと女遊びしとけばよかったな！", cut=("もっと女遊び", "よかったな"), vfront="もっと女遊びしとけばよかったな！", ven="I should've played the field more!")

C("髪型", "word", 68, "かみがた", "hairstyle", "髪型変えたん？似合っとるやん。", "Did you change your hairstyle? It suits you.", "",
  ["hairstyle, haircut", "髪型を変える = to change your hairstyle."], ["髪：hair", "型：shape, style", "Whole: hair style."], ["hairstyle", "haircut", "hairdo"],
  ["A friend notices a new haircut.", "Complimenting someone."], ["髪型変えたん？：did you change your hairstyle?", "似合っとるやん。：it suits you (Kansai)", "Whole: did you change your hairstyle? It suits you."],
  ["Did you change your hairstyle? It suits you.", "New haircut? Looks good on you.", "You changed your hair? It really suits you."],
  line="それ言うと、まだ髪型とかも…", cut=("それ言うとまだ髪型", "髪型とかも"), vfront="それ言うと、まだ髪型とかも…", ven="And if we're on that, my hairstyle too...")

C("こだわる", "word", 70, "こだわる", "to be particular about", "ラーメンの味には、めっちゃこだわっとる。", "I'm really particular about how ramen tastes.", "",
  ["to be particular about, to care a lot about", "Often positive: putting effort into details."], ["こだわる：to be fussy about, stick to", "Whole: to care about the details."], ["be particular", "be picky", "care about"],
  ["They take ramen taste seriously.", "Talking about food."], ["ラーメンの味には、：about ramen's flavour", "めっちゃこだわっとる。：I'm really particular (Kansai)", "Whole: I'm really particular about how ramen tastes."],
  ["I'm really particular about how ramen tastes.", "I'm super picky about ramen.", "Ramen flavour is something I care a lot about."],
  line="もっとこだわっとけと言いたかった、俺は！", word="こだわっ", cut=("もっとこだわっとけ", "俺は"), vfront="もっとこだわっとけと言いたかった、俺は！", ven="I wanted to tell myself to care more about it!", forms=["こだわっ"])

C("相変わらず", "word", 83, "あいかわらず", "as always, still", "お前、相変わらず元気やな。", "You're as lively as ever.", "",
  ["as always, as usual, still", "Something hasn't changed."], ["相：mutual", "変わらず：without changing", "Whole: without changing."], ["as ever", "as usual", "same as always"],
  ["They meet a friend who hasn't changed.", "Greeting an old friend."], ["お前、：you", "相変わらず：as always", "元気やな。：are lively (Kansai)", "Whole: you're as lively as ever."],
  ["You're as lively as ever.", "Still full of energy, I see.", "You haven't changed a bit."],
  line="相変わらず思います！", cut=("相変わらず", "思います"), vfront="相変わらず思います。", ven="I still think that, as always.")

C("坊主", "word", 92, "ぼうず", "buzz cut (shaved head)", "野球部は全員坊主やった。", "Everyone in the baseball club had a buzz cut.", "Japanese school baseball teams often require shaved heads.",
  ["a buzz cut, shaved head; also a Buddhist monk", "坊主にする = to get a buzz cut."], ["坊：monk's lodging", "主：master", "Whole: a monk (shaved head)."], ["buzz cut", "shaved head", "crew cut"],
  ["High school baseball rules.", "Talking about school sport."], ["野球部は：the baseball club", "全員：everyone", "坊主やった。：had a buzz cut (Kansai)", "Whole: everyone in the baseball club had a buzz cut."],
  ["Everyone in the baseball club had a buzz cut.", "The whole baseball team had shaved heads.", "All the baseball guys had buzz cuts."],
  line="坊主してこいって言われて…", cut=("坊主してこい", "言われて"), vfront="坊主してこいって言われて…", ven="They told me to go get a buzz cut...")

C("フラフラ", "word", 95, "ふらふら", "aimlessly, drifting", "夜中までフラフラ遊んどった。", "I'd wander around and mess about until late at night.", "",
  ["aimlessly; unsteadily, dizzily", "フラフラする = to drift around, or to feel dizzy."], ["フラフラ：wobbly, wandering (sound word)", "Whole: wandering."], ["aimlessly", "drifting", "wandering"],
  ["They had no direction as a teen.", "Looking back on their youth."], ["夜中まで：until late at night", "フラフラ：aimlessly", "遊んどった。：I'd hang out (Kansai)", "Whole: I'd wander around and mess about until late at night."],
  ["I'd wander around and mess about until late at night.", "I drifted around till midnight.", "I'd just hang about aimlessly late into the night."],
  line="そっからずっと、なんかフラフラしてたというか…", cut=("そっからずっと", "してたというか"), vfront="そっからずっと、なんかフラフラしてたというか…", ven="From then on I kind of just drifted around...")

C("全うする", "word", 107, "まっとうする", "to see through, complete", "やるって決めたなら、最後まで全うせえよ。", "If you decided to do it, see it through to the end.", "せえ = しろ (Kansai).",
  ["to see through, carry out fully", "Finish a role or task properly."], ["全う：completion", "する：to do", "Whole: to complete."], ["see through", "complete", "fulfil"],
  ["Telling someone not to quit halfway.", "Giving advice."], ["やるって決めたなら、：if you decided to do it", "最後まで：to the end", "全うせえよ。：see it through (Kansai)", "Whole: if you decided to do it, see it through to the end."],
  ["If you decided to do it, see it through to the end.", "You said you'd do it, so finish it properly.", "Once you commit, carry it all the way."],
  line="その3年間は、まっとうしろというか", word="まっとう", cut=("その3年間は", "まっとうしろというか"), vfront="その3年間は、全うしろというか。", ven="Like, see those three years through.", forms=["まっとう"])

C("中途半端", "word", 108, "ちゅうとはんぱ", "half-hearted, halfway", "中途半端にやるなら、やめた方がええ。", "If you're going to do it half-heartedly, better to quit.", "ええ = いい (Kansai).",
  ["half-hearted, halfway, incomplete", "中途半端な気持ち = a half-hearted attitude."], ["中途：midway", "半端：incomplete", "Whole: stopped midway."], ["half-hearted", "halfway", "half-baked"],
  ["They want full effort or nothing.", "Advice to a friend."], ["中途半端にやるなら、：if you'll do it half-heartedly", "やめた方がええ。：better to quit (Kansai)", "Whole: if you're going to do it half-heartedly, better to quit."],
  ["If you're going to do it half-heartedly, better to quit.", "Don't do it by halves.", "Either commit or don't bother."],
  line="中途半端にやるんじゃなくて。", cut=("中途半端に", "じゃなくて"), vfront="中途半端にやるんじゃなくて。", ven="Not doing it half-heartedly.")

C("部室", "word", 113, "ぶしつ", "club room", "放課後はいつも部室でダラダラしとった。", "After school I always lazed around in the club room.", "",
  ["a school club's room", "Where a club keeps its gear and hangs out."], ["部：club", "室：room", "Whole: club room."], ["club room", "clubhouse", "team room"],
  ["Their after-school hangout.", "School memories."], ["放課後は：after school", "いつも：always", "部室で：in the club room", "ダラダラしとった。：lazed around (Kansai)", "Whole: after school I always lazed around in the club room."],
  ["After school I always lazed around in the club room.", "We'd hang out in the club room after class.", "The club room was where I killed time after school."],
  line="だから部室でしとけ、とかね。")

C("ハマる", "word", 122, "はまる", "to get hooked on", "最近、このゲームにめっちゃハマっとる。", "I'm really hooked on this game lately.", "",
  ["to get hooked on, get into; to fit", "〜にハマる = to be really into something."], ["ハマる：to fit in, sink into", "Whole: to get sucked into."], ["get hooked", "be into", "get addicted"],
  ["They can't stop playing.", "Talking about games."], ["最近、：lately", "このゲームに：on this game", "めっちゃハマっとる。：am really hooked (Kansai)", "Whole: I'm really hooked on this game lately."],
  ["I'm really hooked on this game lately.", "I've been super into this game.", "I can't put this game down lately."],
  line="オンラインゲームハマりすぎたから…", word="ハマり", cut=("オンラインゲームハマり", "すぎたから"), vfront="オンラインゲームハマりすぎたから…", ven="Because I got way too into online games...", forms=["ハマり"])

C("週刊誌", "word", 147, "しゅうかんし", "weekly magazine (tabloid)", "あの芸能人、また週刊誌に撮られとるやん。", "That celebrity got snapped by a tabloid again.", "",
  ["a weekly magazine, often a gossip tabloid", "週刊文春 etc. chase celebrity scandals."], ["週刊：weekly", "誌：magazine", "Whole: weekly magazine."], ["tabloid", "weekly magazine", "gossip mag"],
  ["A celebrity scandal again.", "Talking about the news."], ["あの芸能人、：that celebrity", "また：again", "週刊誌に撮られとるやん。：got photographed by a tabloid (Kansai)", "Whole: that celebrity got snapped by a tabloid again."],
  ["That celebrity got snapped by a tabloid again.", "The tabloids caught that celeb again.", "Another tabloid shot of that celebrity."],
  line="週刊誌に追われるから気をつけろ！", cut=("週刊誌に追われる", "気を付けろ"), vfront="週刊誌に追われるから気をつけろ！", ven="Watch out, the tabloids will be after you!")

C("自宅", "word", 148, "じたく", "one's home", "今日は自宅でゆっくりするわ。", "I'm taking it easy at home today.", "",
  ["your own home, residence", "More formal than 家."], ["自：self", "宅：house", "Whole: one's own house."], ["home", "my place", "residence"],
  ["A lazy day in.", "Weekend plans."], ["今日は：today", "自宅で：at home", "ゆっくりするわ。：I'll take it easy", "Whole: I'm taking it easy at home today."],
  ["I'm taking it easy at home today.", "Just relaxing at home today.", "Staying in and chilling today."],
  line="自宅に1か月間、週刊誌張り付いとったからな！")

C("優等生", "word", 174, "ゆうとうせい", "model student", "兄貴は昔から優等生やった。", "My older brother was always a model student.", "",
  ["an honour student, model student", "Good grades and good behaviour."], ["優等：excellent", "生：student", "Whole: excellent student."], ["model student", "honour student", "goody-two-shoes"],
  ["Comparing themselves to a sibling.", "Talking about family."], ["兄貴は：my older brother", "昔から：since way back", "優等生やった。：was a model student (Kansai)", "Whole: my older brother was always a model student."],
  ["My older brother was always a model student.", "My brother was the good student growing up.", "My big brother was a straight-A type."],
  line="優等生で。", cut=("優等生で", "優等生で"), vfront="優等生で。", ven="A model student.", forms=["優等生"])

C("経営", "word", 191, "けいえい", "running (a business)", "友達が駅前でカフェ経営しとる。", "My friend runs a café in front of the station.", "",
  ["management, running a business", "会社経営 = running a company."], ["経：manage", "営：operate", "Whole: management."], ["run", "manage", "operate"],
  ["Their friend owns a café.", "Talking about friends' jobs."], ["友達が：my friend", "駅前で：in front of the station", "カフェ経営しとる。：runs a café (Kansai)", "Whole: my friend runs a café in front of the station."],
  ["My friend runs a café in front of the station.", "My mate owns a café by the station.", "A friend of mine manages a café near the station."],
  line="会社経営したりとかするけど…", cut=("会社経営", "するけど"), vfront="会社経営したりとかするけど…", ven="I run a company and stuff, but...")

C("会社員", "word", 194, "かいしゃいん", "office worker", "大学出て、普通の会社員になった。", "After uni I became a regular office worker.", "",
  ["company employee, office worker", "A salaried job at a company."], ["会社：company", "員：member", "Whole: company member."], ["office worker", "employee", "salaryman"],
  ["They took an ordinary job.", "Talking about careers."], ["大学出て、：after leaving uni", "普通の：ordinary", "会社員になった。：became an office worker", "Whole: after uni I became a regular office worker."],
  ["After uni I became a regular office worker.", "I got a normal company job after university.", "I ended up as an ordinary employee after uni."],
  line="会社員でおった時の自分の道とか", cut=("会社員でおった", "道とか"), vfront="会社員でおった時の自分の道とか…", ven="The path where I'd stayed an office worker...")

C("職業", "word", 200, "しょくぎょう", "occupation, job", "YouTuberって、今は人気の職業やな。", "YouTuber is a popular job these days.", "",
  ["occupation, profession", "Formal word for a job type."], ["職：employment", "業：business", "Whole: line of work."], ["occupation", "profession", "job"],
  ["Jobs kids want now.", "Talking about careers."], ["YouTuberって、：YouTuber", "今は：nowadays", "人気の職業やな。：is a popular job (Kansai)", "Whole: YouTuber is a popular job these days."],
  ["YouTuber is a popular job these days.", "Being a YouTuber is a hot career now.", "Lots of people want to be YouTubers now."],
  line="凄い特殊な職業というかさ！", cut=("凄い特殊な職業", "というかさ"), vfront="すごい特殊な職業というかさ。", ven="It's a really unusual kind of job, you know?")

C("選手", "word", 199, "せんしゅ", "player, athlete", "あの選手、めっちゃ足速いな。", "That player is really fast.", "",
  ["a player, athlete", "スポーツ選手 = pro athlete."], ["選：chosen", "手：person (doing)", "Whole: a chosen player."], ["player", "athlete", "competitor"],
  ["Watching a match.", "Commenting on sport."], ["あの選手、：that player", "めっちゃ：really (Kansai)", "足速いな。：is fast", "Whole: that player is really fast."],
  ["That player is really fast.", "That athlete's got serious speed.", "Wow, that player can run."],
  line="スポーツ選手って、すごい特殊な職業というかさ！", cut=("スポーツ選手って", "職業というかさ"), vfront="スポーツ選手って、すごい特殊な職業というかさ。", ven="Pro athletes are a really unusual kind of job, you know?")

C("一線を画す", "chunk", 203, "いっせんをかくす", "to be on another level", "あの人の歌は、他とは一線を画しとる。", "That person's singing is on a different level from the rest.", "",
  ["to stand apart from, to be clearly different", "Literally 'draw a line'. A compliment."], ["一線：a line", "を画す：to draw", "Whole: to draw a line (between)."], ["stand apart", "be in a league of its own", "set apart"],
  ["They're impressed by a singer.", "Praising someone's talent."], ["あの人の歌は、：that person's singing", "他とは：from the others", "一線を画しとる。：is on another level (Kansai)", "Whole: that person's singing is on a different level from the rest."],
  ["That person's singing is on a different level from the rest.", "Their voice is in a league of its own.", "That singer really stands apart."],
  line="ちょっと他の仕事とは、まだ一線を画しとるやんか。", word="一線を画し", cut=("ちょっと他の仕事とは", "やんか"), vfront="ちょっと他の仕事とは、まだ一線を画しとるやんか。", ven="It stands apart from other jobs, right?", forms=["一線"])

C("格好良さ", "word", 204, "かっこよさ", "coolness", "あの先輩の格好良さに憧れとった。", "I looked up to how cool that senior was.", "",
  ["coolness, being cool", "格好良い (cool) + さ (-ness)."], ["格好良：cool", "さ：-ness", "Whole: coolness."], ["coolness", "style", "cool factor"],
  ["They admired an older student.", "School memories."], ["あの先輩の：that senior's", "格好良さに：coolness", "憧れとった。：I looked up to (Kansai)", "Whole: I looked up to how cool that senior was."],
  ["I looked up to how cool that senior was.", "I admired that senior's cool vibe.", "That upperclassman was so cool, I wanted to be him."],
  line="ちょっと格好良さがあるやん！", cut=("ちょっと格好良さ", "あるやん"), vfront="ちょっとかっこよさがあるやん！", ven="There's something cool about it!")

C("は別として", "chunk", 209, "はべつとして", "setting aside", "勝つか負けるかは別として、楽しもうや。", "Win or lose aside, let's enjoy it.", "",
  ["setting aside, regardless of", "X は別として = leaving X out of it."], ["は：as for", "別：separate", "として：as", "Whole: treating it as separate."], ["setting aside", "regardless of", "putting aside"],
  ["Before a game with friends.", "Encouraging the team."], ["勝つか負けるかは別として、：win or lose aside", "楽しもうや。：let's enjoy it (Kansai)", "Whole: win or lose aside, let's enjoy it."],
  ["Win or lose aside, let's enjoy it.", "Never mind winning, let's have fun.", "Whatever the result, let's enjoy it."],
  line="プロになるかならないかは別として", word="別として", forms=["別として"])

C("大会", "word", 215, "たいかい", "tournament", "来月、ゲームの大会に出るねん。", "I'm entering a gaming tournament next month.", "",
  ["a tournament, competition, convention", "最後の大会 = the final tournament (of school sport)."], ["大：big", "会：meeting", "Whole: big meet."], ["tournament", "competition", "championship"],
  ["They signed up for an esports event.", "Talking about plans."], ["来月、：next month", "ゲームの大会に：a gaming tournament", "出るねん。：I'm entering (Kansai)", "Whole: I'm entering a gaming tournament next month."],
  ["I'm entering a gaming tournament next month.", "I've got a game tournament next month.", "Next month I'm competing in a gaming tournament."],
  line="最後の大会とかで負けて…", cut=("最後の大会", "負けて"), vfront="最後の大会とかで負けて…", ven="Losing at the final tournament...")

C("分かち合う", "word", 218, "わかちあう", "to share (feelings)", "嬉しいことは、みんなで分かち合いたいな。", "I want to share the good things with everyone.", "",
  ["to share (joy, pain, experiences)", "Used for feelings, not objects."], ["分かち：dividing", "合う：each other", "Whole: to divide between each other."], ["share", "go through together", "share in"],
  ["They want to celebrate together.", "Talking about friends."], ["嬉しいことは、：happy things", "みんなで：with everyone", "分かち合いたいな。：I want to share", "Whole: I want to share the good things with everyone."],
  ["I want to share the good things with everyone.", "Good times are better shared.", "I want everyone to enjoy the happy moments with me."],
  line="仲間と分かち合えるぐらいの熱量で、やりたかったなって", word="分かち合える", cut=("仲間と分かち合える", "やりたかったな"), vfront="仲間と分かち合えるぐらいの熱量で、やりたかったなって。", ven="I wish I'd put in enough passion to share it with teammates.", forms=["分かち合"])

C("初戦", "word", 229, "しょせん", "first match", "うちのチーム、初戦で負けてもうた。", "Our team lost in the first match.", "もうた = しまった (Kansai).",
  ["the first match, first round", "初戦敗退 = out in the first round."], ["初：first", "戦：battle", "Whole: first battle."], ["first round", "opening match", "first game"],
  ["A disappointing tournament.", "Talking about sport."], ["うちのチーム、：our team", "初戦で：in the first match", "負けてもうた。：ended up losing (Kansai)", "Whole: our team lost in the first match."],
  ["Our team lost in the first match.", "We got knocked out in round one.", "We lost our opening game."],
  line="初戦で負けて…", cut=("初戦で負けて", "初戦で負けて"), vfront="初戦で負けて…", ven="We lost the first match...")

C("仕方ない", "word", None, "しかたない", "it can't be helped", "雨やし、仕方ないな。また今度行こか。", "It's raining, so it can't be helped. Let's go another time.", "行こか = 行こうか (Kansai).",
  ["it can't be helped, no choice", "Also: can't stand it (〜て仕方ない)."], ["仕方：way of doing", "ない：there isn't", "Whole: there's no way."], ["can't be helped", "oh well", "no choice"],
  ["Rain ruined their plans.", "Giving up on plans."], ["雨やし、：it's raining, so (Kansai)", "仕方ないな。：it can't be helped", "また今度行こか。：let's go another time (Kansai)", "Whole: it's raining, so it can't be helped. Let's go another time."],
  ["It's raining, so it can't be helped. Let's go another time.", "Oh well, it's raining. Another time.", "Nothing we can do with this rain. Next time."])

C("外野", "word", 244, "がいや", "the outfield", "俺は中学の時、外野守っとった。", "In middle school I played the outfield.", "",
  ["the outfield (baseball); outsiders, spectators", "外野組 = the outfield group."], ["外：outside", "野：field", "Whole: outside field."], ["outfield", "outfielders", "outsiders"],
  ["Their baseball position.", "Talking about school sport."], ["俺は：I", "中学の時、：in middle school", "外野守っとった。：played the outfield (Kansai)", "Whole: in middle school I played the outfield."],
  ["In middle school I played the outfield.", "I was an outfielder in middle school.", "I covered the outfield back in middle school."],
  line="外野組には全員…")

C("やる気", "word", 247, "やるき", "motivation", "朝はやる気が全然出えへん。", "I can't get any motivation in the morning.", "出えへん = 出ない (Kansai).",
  ["motivation, drive", "やる気がある/ない = motivated/not."], ["やる：to do", "気：spirit", "Whole: the will to do."], ["motivation", "drive", "will"],
  ["Mornings are hard.", "Complaining about mornings."], ["朝は：in the morning", "やる気が：motivation", "全然出えへん。：won't come at all (Kansai)", "Whole: I can't get any motivation in the morning."],
  ["I can't get any motivation in the morning.", "Mornings, I've got zero drive.", "I just can't get going in the morning."],
  line="やる気のやつが固まっとったのが…")

C("監督", "word", 271, "かんとく", "coach, director", "監督にめっちゃ怒られたわ。", "I got really told off by the coach.", "",
  ["coach, manager (sport); director (film)", "映画監督 = film director."], ["監：oversee", "督：command", "Whole: overseer."], ["coach", "manager", "director"],
  ["Practice went badly.", "Talking about club activities."], ["監督に：by the coach", "めっちゃ：really (Kansai)", "怒られたわ。：I got told off", "Whole: I got really told off by the coach."],
  ["I got really told off by the coach.", "The coach really chewed me out.", "Coach got so mad at me."],
  line="でも監督には…")

C("ざるを得ない", "chunk", 274, "ざるをえない", "have no choice but to", "雨やったら、中止にせざるを得ないな。", "If it rains, we'll have no choice but to cancel.", "する becomes せざるを得ない.",
  ["have no choice but to", "Verb in ない-stem + ざるを得ない. 使わざるを得ない = have to use (them)."], ["ざる：not (old negative)", "を得ない：cannot get", "Whole: cannot not do."], ["have no choice but to", "be forced to", "can't help but"],
  ["The weather may cancel an event.", "Planning an outing."], ["雨やったら、：if it rains (Kansai)", "中止にせざるを得ないな。：we'll have no choice but to cancel", "Whole: if it rains, we'll have no choice but to cancel."],
  ["If it rains, we'll have no choice but to cancel.", "Rain means we'll have to call it off.", "If it rains, cancelling is the only option."],
  line="実力あるから、使わざるを得ないっていうか", word="使わざるを得ない", forms=["使わざる"])

C("嫌でも", "chunk", 290, "いやでも", "whether you like it or not", "大人になったら、嫌でも働かなあかんで。", "When you're an adult, you have to work whether you like it or not.", "なあかん = なければならない (Kansai).",
  ["whether you like it or not, inevitably", "嫌 (unwilling) + でも (even)."], ["嫌：unwilling", "でも：even if", "Whole: even if unwilling."], ["like it or not", "inevitably", "no matter what"],
  ["Advice to a teenager.", "Talking about growing up."], ["大人になったら、：when you're an adult", "嫌でも：like it or not", "働かなあかんで。：you have to work (Kansai)", "Whole: when you're an adult, you have to work whether you like it or not."],
  ["When you're an adult, you have to work whether you like it or not.", "Like it or not, adults have to work.", "Once you grow up, you'll be working no matter what."],
  line="そんなの社会では嫌でも経験するからさ", word="嫌でも", cut=("社会では嫌でも", "するからさ"), vfront="社会で嫌でも経験するからさ。", ven="You'll go through that in the real world whether you like it or not.")

C("株", "word", 302, "かぶ", "stocks, shares", "最近、株始めてん。", "I started investing in stocks recently.", "始めてん = 始めたんだ (Kansai).",
  ["stocks, shares", "株をする = to trade stocks."], ["株：stock (also: tree stump)", "Whole: stock."], ["stocks", "shares", "the stock market"],
  ["A new hobby with money.", "Chatting about investing."], ["最近、：recently", "株始めてん。：I started stocks (Kansai)", "Whole: I started investing in stocks recently."],
  ["I started investing in stocks recently.", "I got into stocks lately.", "I've just started trading shares."],
  line="株とかしといてほしかったなっていう", cut=("株とかしといて", "なっていう"), vfront="株とかしといてほしかったなっていう。", ven="I wish I'd done stocks and stuff.")

C("虫取り", "word", 319, "むしとり", "bug catching", "夏休みは毎日虫取りしとった。", "Every day of the summer holidays I'd go bug catching.", "",
  ["bug catching (a classic Japanese kids' summer activity)", "Beetles, cicadas, with a net."], ["虫：bugs", "取り：catching", "Whole: bug catching."], ["bug catching", "insect hunting", "catching beetles"],
  ["Childhood summers in the countryside.", "Nostalgic talk."], ["夏休みは：in the summer holidays", "毎日：every day", "虫取りしとった。：I'd go bug catching (Kansai)", "Whole: every day of the summer holidays I'd go bug catching."],
  ["Every day of the summer holidays I'd go bug catching.", "I caught bugs all summer as a kid.", "Summer holidays meant bug hunting every day."],
  line="一緒に虫取りしたりとか", cut=("一緒に虫取り", "したりとか"), vfront="一緒に虫取りしたりとか…", ven="Going bug catching together and stuff...")

C("ガン", "word", 337, "がん", "cancer", "タバコはガンになりやすいらしいで。", "Apparently smoking makes you more likely to get cancer.", "Written 癌, often in katakana.",
  ["cancer", "ガンになる = to get cancer."], ["ガン：cancer (癌)", "Whole: cancer."], ["cancer", "tumour", "the big C"],
  ["Warning a friend about smoking.", "Health talk."], ["タバコは：smoking", "ガンになりやすい：makes cancer likely", "らしいで。：apparently (Kansai)", "Whole: apparently smoking makes you more likely to get cancer."],
  ["Apparently smoking makes you more likely to get cancer.", "They say cigarettes raise your cancer risk.", "Smoking gives you cancer, apparently."],
  line="おじいちゃんがガンで亡くなったんですけど")

C("亡くなる", "word", 337, "なくなる", "to pass away", "去年、近所のおばあちゃんが亡くなった。", "Last year an old lady in my neighbourhood passed away.", "Polite way to say 死ぬ.",
  ["to pass away, die", "Softer than 死ぬ. Don't mix up with 無くなる (to be lost)."], ["亡：death", "くなる：(verb ending)", "Whole: to pass away."], ["pass away", "die", "be lost"],
  ["Sad news from the neighbourhood.", "Talking about someone's death."], ["去年、：last year", "近所のおばあちゃんが：an old lady in the neighbourhood", "亡くなった。：passed away", "Whole: last year an old lady in my neighbourhood passed away."],
  ["Last year an old lady in my neighbourhood passed away.", "A neighbour's grandma died last year.", "We lost an elderly neighbour last year."],
  line="おじいちゃんがガンで亡くなったんですけど", cut=("おじいちゃんがガン", "亡くなったんですけど"), vfront="おじいちゃんがガンで亡くなったんですけど…", ven="My grandpa died of cancer, and...", forms=["亡くな"])

C("弱る", "word", 341, "よわる", "to weaken", "熱で体が弱っとる。", "My body's weak from a cold.", "",
  ["to weaken, grow weak", "体が弱る = your body gets weak."], ["弱：weak", "る：(verb ending)", "Whole: to become weak."], ["weaken", "grow weak", "wear down"],
  ["They're sick in bed.", "Explaining how they feel."], ["風邪で：from a cold", "体が：my body", "弱っとる。：is weakened (Kansai)", "Whole: my body's weak from a cold."],
  ["My body's weak from a cold.", "This cold's really worn me down.", "I'm run down from being sick."],
  line="弱っていくスピードが", word="弱っ", cut=("弱っていくスピード", "スピードが"), vfront="弱っていくスピードが…", ven="How fast he got weaker...", forms=["弱っ"])

C("半年", "word", 343, "はんとし", "half a year", "日本語始めて、もう半年たったわ。", "It's already been half a year since I started Japanese.", "",
  ["half a year, six months", "半年ぶり = for the first time in six months."], ["半：half", "年：year", "Whole: half year."], ["six months", "half a year", "half-year"],
  ["Checking their progress.", "Talking about studying."], ["日本語始めて、：since starting Japanese", "もう：already", "半年たったわ。：half a year has passed", "Whole: it's already been half a year since I started Japanese."],
  ["It's already been half a year since I started Japanese.", "Six months of Japanese already.", "I've been learning Japanese for six months now."],
  line="で、半年ぐらいで亡くなったんですよね", cut=("半年ぐらいで", "亡くなったんですよね"), vfront="で、半年ぐらいで亡くなったんですよね。", ven="And he passed away in about six months.")

C("末期", "word", 346, "まっき", "terminal stage", "ガンが見つかった時には、もう末期やった。", "By the time the cancer was found, it was already terminal.", "",
  ["the final stage, terminal stage", "Also slang: 末期 = 'hopeless'."], ["末：end", "期：period", "Whole: end period."], ["terminal stage", "final stage", "end stage"],
  ["A late diagnosis.", "Talking about illness."], ["ガンが見つかった時には、：when the cancer was found", "もう：already", "末期やった。：was terminal (Kansai)", "Whole: by the time the cancer was found, it was already terminal."],
  ["By the time the cancer was found, it was already terminal.", "It was already end-stage when they caught it.", "They found it too late, it was terminal."],
  line="もう結構末期っていうか", cut=("もう結構末期", "っていうか"), vfront="もう結構末期っていうか…", ven="It was pretty much at the final stage...")

C("聞かす", "word", 350, "きかす", "to tell, let hear", "その話、親から聞かされとった。", "I'd heard that story from my parents.", "聞かされる = be told (often something you didn't ask for).",
  ["to tell, let (someone) hear", "Passive 聞かされる = to be told."], ["聞か：hear", "す：make (causative)", "Whole: make hear."], ["tell", "inform", "let hear"],
  ["Family stories.", "Talking about the past."], ["その話、：that story", "親から：from my parents", "聞かされとった。：I'd been told (Kansai)", "Whole: I'd heard that story from my parents."],
  ["I'd heard that story from my parents.", "My parents told me that one.", "My folks had told me about that."],
  line="親から何も聞かされてなくて", word="聞かされ", cut=("何も聞かされてなくて", "何も聞かされてなくて"), vfront="何も聞かされてなくて…", ven="We hadn't been told anything...", forms=["聞かされ"])

C("葬式", "word", 360, "そうしき", "funeral", "昨日、親戚の葬式に行ってきた。", "Yesterday I went to a relative's funeral.", "",
  ["a funeral", "お葬式 is the polite form."], ["葬：burial", "式：ceremony", "Whole: burial ceremony."], ["funeral", "memorial service", "burial"],
  ["A family loss.", "Telling a friend what they did."], ["昨日、：yesterday", "親戚の葬式に：to a relative's funeral", "行ってきた。：went", "Whole: yesterday I went to a relative's funeral."],
  ["Yesterday I went to a relative's funeral.", "I was at a family funeral yesterday.", "Went to my relative's funeral yesterday."],
  line="結局まあ、葬式ぐらいしか出てないんで", cut=("結局まぁ葬式", "出てないんで"), vfront="結局まあ、葬式ぐらいしか出てないんで。", ven="In the end, I only made it to the funeral.")

C("身近", "word", 372, "みぢか", "close (to you)", "身近な人ほど、大事にせなあかんで。", "The people closest to you are the ones to treasure.", "せなあかん = しなければならない (Kansai).",
  ["close to you, familiar, near at hand", "身近な人 = people close to you."], ["身：body, self", "近：near", "Whole: near yourself."], ["close", "familiar", "near"],
  ["A reminder to value family.", "Giving life advice."], ["身近な人ほど、：the closer someone is", "大事にせなあかんで。：the more you must treasure them (Kansai)", "Whole: the people closest to you are the ones to treasure."],
  ["The people closest to you are the ones to treasure.", "Look after the people near you.", "Cherish the people closest to you."],
  line="自分の身近な人が死んだりとかしたら", cut=("自分の身近な人", "したら"), vfront="自分の身近な人が死んだりとかしたら…", ven="When someone close to you dies...")

C("交流", "word", 398, "こうりゅう", "interaction, exchange", "日本人と交流できるイベントに行ってみた。", "I tried going to an event where you can mix with Japanese people.", "",
  ["interaction, exchange (between people)", "交流会 = a meet-up."], ["交：mix", "流：flow", "Whole: mixing flow."], ["interaction", "exchange", "socialising"],
  ["Looking for language exchange.", "Talking about meeting people."], ["日本人と：with Japanese people", "交流できる：can mix", "イベントに行ってみた。：tried going to an event", "Whole: I tried going to an event where you can mix with Japanese people."],
  ["I tried going to an event where you can mix with Japanese people.", "I went to a Japanese meet-up.", "I checked out an exchange event with Japanese people."],
  line="交流深めていって")

C("深める", "word", 398, "ふかめる", "to deepen", "旅行して、友達との仲を深めたい。", "I want to get closer to my friends by travelling together.", "",
  ["to deepen", "仲を深める = to get closer; 理解を深める = deepen understanding."], ["深：deep", "める：make", "Whole: make deep."], ["deepen", "strengthen", "build up"],
  ["Planning a trip with friends.", "Talking about friendship."], ["旅行して、：by travelling", "友達との仲を：my relationship with friends", "深めたい。：want to deepen", "Whole: I want to get closer to my friends by travelling together."],
  ["I want to get closer to my friends by travelling together.", "A trip would bring us closer.", "I want to deepen my friendships with a trip."],
  line="交流深めていって", word="深め", cut=("交流深め", "いって"), vfront="交流深めていって…", ven="Getting closer to them...", forms=["深め"])

C("目の前のことしか見えない", "chunk", 410, "めのまえのことしかみえない", "can only see what's right in front of you", "テスト前は、目の前のことしか見えへん。", "Before tests I can only think about what's right in front of me.", "見えへん = 見えない (Kansai).",
  ["only able to focus on the here and now; short-sighted", "Can be good (focused) or bad (no big picture)."], ["目の前のこと：things in front of your eyes", "しか見えない：can only see", "Whole: can only see what's in front of you."], ["tunnel vision", "short-sighted", "only the here and now"],
  ["Exam stress narrows their focus.", "Talking about study."], ["テスト前は、：before tests", "目の前のことしか見えへん。：I can only see what's in front of me (Kansai)", "Whole: before tests I can only think about what's right in front of me."],
  ["Before tests I can only think about what's right in front of me.", "I get tunnel vision before exams.", "Exams make me focus only on the here and now."],
  line="目の前の事しか見えてないとか", word="目の前の事しか見えてない", cut=("目の前の事しか", "見えてないとか"), vfront="目の前のことしか見えてないとか…", ven="Only seeing what's right in front of you...", forms=["目の前の事しか"])

C("根拠のない自信", "chunk", 419, "こんきょのないじしん", "baseless confidence", "若い頃は、根拠のない自信だけはあったわ。", "When I was young, the one thing I had was baseless confidence.", "根拠 = basis, grounds.",
  ["confidence with no basis", "Often said fondly about youth."], ["根拠：basis, grounds", "のない：without", "自信：confidence", "Whole: confidence without grounds."], ["baseless confidence", "blind confidence", "unfounded self-belief"],
  ["Looking back on being young.", "Reflecting on youth."], ["若い頃は、：when I was young", "根拠のない自信だけは：only baseless confidence", "あったわ。：I had", "Whole: when I was young, the one thing I had was baseless confidence."],
  ["When I was young, the one thing I had was baseless confidence.", "Young me was full of confidence for no reason.", "I was confident about nothing in particular back then."],
  line="なんかほんとに根拠のない自信を持って、生きてましたね", word="根拠のない自信", cut=("根拠のない自信", "生きてましたね"), vfront="根拠のない自信を持って、生きてましたね。", ven="I lived with totally baseless confidence.", forms=["根拠"])

C("若さ", "word", 434, "わかさ", "youth", "若さだけで何とかなると思っとった。", "I thought youth alone would get me through.", "",
  ["youth, being young", "若い (young) + さ (-ness)."], ["若：young", "さ：-ness", "Whole: youngness."], ["youth", "being young", "youthfulness"],
  ["Looking back at their younger self.", "Reflecting on the past."], ["若さだけで：with youth alone", "何とかなると：it'll work out", "思っとった。：I thought (Kansai)", "Whole: I thought youth alone would get me through."],
  ["I thought youth alone would get me through.", "I figured being young was enough.", "I thought I'd get by on youth."],
  line="若さってね、すぐ消えちゃうんでね", cut=("若さってね", "消えちゃうんでね"), vfront="若さってね、すぐ消えちゃうんでね。", ven="Youth disappears fast, you know.")

C("太る", "word", 441, "ふとる", "to put on weight", "正月に食べすぎて太ってもうた。", "I ate too much over New Year and put on weight.", "もうた = しまった (Kansai).",
  ["to gain weight, get fat", "Past 太った = have got fatter. 太っている = is fat."], ["太：fat, thick", "る：(verb ending)", "Whole: to get fat."], ["gain weight", "get fat", "put on weight"],
  ["Holiday eating.", "Complaining about weight."], ["正月に：at New Year", "食べすぎて：ate too much", "太ってもうた。：ended up putting on weight (Kansai)", "Whole: I ate too much over New Year and put on weight."],
  ["I ate too much over New Year and put on weight.", "New Year feasting made me gain weight.", "Overate at New Year and got chubby."],
  line="俺ずっと太らへんやろと思ったんですよ", word="太ら", cut=("俺ずっと太らへん", "思ったんですよ"), vfront="俺ずっと太らへんやろと思ったんですよ。", ven="I always thought I'd never get fat.", forms=["太ら"])

C("びっくり", "word", 448, "びっくり", "surprise, shock", "急に後ろから声かけられて、びっくりしたわ。", "Someone called out from behind me and I got a fright.", "",
  ["surprise, shock", "びっくりする = to be surprised."], ["びっくり：startled (sound word)", "Whole: surprise."], ["surprised", "startled", "shocked"],
  ["Someone startled them.", "Reacting to a surprise."], ["急に：suddenly", "後ろから声かけられて、：someone called out from behind", "びっくりしたわ。：I got a fright", "Whole: someone called out from behind me and I got a fright."],
  ["Someone called out from behind me and I got a fright.", "I jumped when someone called me from behind.", "Someone spoke behind me and scared me."],
  line="ちょっとびっくりしますしね", cut=("ちょっとびっくり", "しますしね"), vfront="ちょっとびっくりしますしね。", ven="It's a bit of a shock.")

C("糖分", "word", 456, "とうぶん", "sugar (content)", "最近、糖分取りすぎとるかも。", "I might be having too much sugar lately.", "",
  ["sugar, sugar content", "糖分を取る = to take in sugar."], ["糖：sugar", "分：portion, content", "Whole: sugar content."], ["sugar", "sugar intake", "sweets"],
  ["Worrying about diet.", "Health talk."], ["最近、：lately", "糖分取りすぎとる：taking in too much sugar (Kansai)", "かも。：maybe", "Whole: I might be having too much sugar lately."],
  ["I might be having too much sugar lately.", "I've probably been eating too much sugar.", "Maybe I'm overdoing the sugar these days."],
  line="今は糖分気にしたりとか", cut=("今は糖分", "したりとか"), vfront="今は糖分気にしたりとか…", ven="Now I watch my sugar and stuff...")

C("一見", "word", 471, "いっけん", "at first glance", "一見怖そうやけど、めっちゃ優しい人やで。", "He looks scary at first glance, but he's really kind.", "",
  ["at first glance, seemingly", "一見〜けど = looks ~ but actually..."], ["一：one", "見：look", "Whole: one look."], ["at first glance", "seemingly", "on the surface"],
  ["Describing someone misjudged.", "Talking about a person."], ["一見怖そうやけど、：looks scary at first glance but (Kansai)", "めっちゃ優しい人やで。：is a really kind person (Kansai)", "Whole: he looks scary at first glance, but he's really kind."],
  ["He looks scary at first glance, but he's really kind.", "He seems intimidating, but he's a sweetheart.", "Looks scary, but he's actually so nice."],
  line="一見無駄に見えた時間も", cut=("一見無駄", "時間も"), vfront="一見無駄に見えた時間も…", ven="Even time that seemed wasted at first glance...")

C("堕落", "word", 475, "だらく", "degenerate, lazy (life)", "休みの間、堕落した生活しとったわ。", "During the break I lived a lazy, degenerate life.", "",
  ["degeneration, corruption; a lazy, dissolute life", "堕落した生活 = a slacker lifestyle."], ["堕：fall", "落：drop", "Whole: falling down."], ["lazy", "degenerate", "dissolute"],
  ["They did nothing all holiday.", "Joking about a lazy break."], ["休みの間、：during the break", "堕落した生活：a degenerate life", "しとったわ。：was living (Kansai)", "Whole: during the break I lived a lazy, degenerate life."],
  ["During the break I lived a lazy, degenerate life.", "I was a total slob over the holidays.", "I just lazed around all break."],
  line="その当時、堕落した生活を送っとったから", word="堕落", cut=("その当時だらく", "送っとったから"), vfront="その当時、堕落した生活を送っとったから…", ven="Because I was living a lazy life back then...", forms=["だらく"])

C("歩む", "word", 518, "あゆむ", "to walk (a path in life)", "自分の決めた道を歩んでいきたい。", "I want to walk the path I chose for myself.", "",
  ["to walk, follow (a life path)", "More literary than 歩く. 人生を歩む = to live your life."], ["歩：walk", "む：(verb ending)", "Whole: to walk."], ["walk", "follow", "lead (a life)"],
  ["Making their own choices.", "Talking about the future."], ["自分の決めた道を：the path I decided", "歩んでいきたい。：want to walk", "Whole: I want to walk the path I chose for myself."],
  ["I want to walk the path I chose for myself.", "I want to live life my own way.", "I'll follow the road I picked."],
  line="もう1回同じ人生歩んでもいいかなって", word="歩ん", cut=("もう1回同じ人生", "いいかなって"), vfront="もう1回同じ人生歩んでもいいかなって…", ven="I'd happily live the same life again...", forms=["歩ん"])

C("充実", "word", 520, "じゅうじつ", "fulfilment", "毎日、仕事も趣味も充実しとる。", "Every day, both work and hobbies feel fulfilling.", "",
  ["fulfilment, being full and rich", "充実している = is fulfilling, rich."], ["充：fill", "実：fruit, substance", "Whole: filled with substance."], ["fulfilling", "full", "rewarding"],
  ["Life is going well.", "Talking about their life."], ["毎日、：every day", "仕事も趣味も：both work and hobbies", "充実しとる。：are fulfilling (Kansai)", "Whole: every day, both work and hobbies feel fulfilling."],
  ["Every day, both work and hobbies feel fulfilling.", "Work and hobbies are both going great.", "My days are full, work and fun alike."],
  line="今の人生を充実してるんで", cut=("今の人生", "充実してるんで"), vfront="今の人生を充実してるんで。", ven="My life right now is really fulfilling.")

C("是非", "word", 551, "ぜひ", "by all means, please", "大阪来たら、是非うちに寄ってや。", "When you come to Osaka, please drop by my place.", "",
  ["by all means, definitely, please do", "Adds warmth to an invitation or request."], ["是：right", "非：wrong", "Whole: (right or wrong) by all means."], ["by all means", "definitely", "please do"],
  ["Inviting a friend over.", "Making an invitation."], ["大阪来たら、：when you come to Osaka", "是非：by all means", "うちに寄ってや。：drop by my place (Kansai)", "Whole: when you come to Osaka, please drop by my place."],
  ["When you come to Osaka, please drop by my place.", "Definitely come visit when you're in Osaka.", "If you're ever in Osaka, you must drop by."],
  line="よかったらグッドボタンも是非", cut=("よかったらグッドボタン", "是非"), vfront="よかったらグッドボタンも是非。", ven="And hit the like button too, if you liked it.")

C("散々", "word", 571, "さんざん", "plenty, thoroughly", "その話、もう散々聞いたわ。", "I've already heard that story plenty of times.", "",
  ["plenty, a lot (more than enough); terrible", "散々な目にあう = to have an awful time."], ["散：scatter", "々：(repeat)", "Whole: scattered all over."], ["plenty", "over and over", "to death"],
  ["A friend repeats an old story.", "Teasing a friend."], ["その話、：that story", "もう：already", "散々聞いたわ。：I've heard plenty", "Whole: I've already heard that story plenty of times."],
  ["I've already heard that story plenty of times.", "I've heard that one a million times.", "You've told me that story to death."],
  line="さっきも散々聞いとったわけやから", cut=("さっきも散々", "訳やから"), vfront="さっきも散々聞いとったわけやから。", ven="You already heard plenty of it earlier.")


OV = {
"あるっちゃある": ("悩みはあるっちゃあるけど、大丈夫やで。", "I've got worries, sort of, but I'm fine.", ["悩みは：worries", "あるっちゃあるけど、：there are, sort of, but", "大丈夫やで。：I'm fine (Kansai)", "Whole: I've got worries, sort of, but I'm fine."], ["I've got worries, sort of, but I'm fine.", "I guess I have some worries, but I'm okay.", "There are a few, but I'm all right."]),
"卓球": ("学校で友達とよく卓球しとった。", "I used to play table tennis with friends at school a lot.", ["学校で：at school", "友達とよく：often with friends", "卓球しとった。：played table tennis (Kansai)", "Whole: I used to play table tennis with friends at school a lot."], ["I used to play table tennis with friends at school a lot.", "We played ping pong at school all the time.", "Table tennis with friends was a school thing for me."]),
"フラフラ": ("夜遅くまでフラフラ遊んどった。", "I'd wander around and mess about until late.", ["夜遅くまで：until late at night", "フラフラ：aimlessly", "遊んどった。：I'd hang out (Kansai)", "Whole: I'd wander around and mess about until late."], ["I'd wander around and mess about until late.", "I drifted around till late at night.", "I'd just hang about aimlessly till late."]),
"部室": ("放課後はいつも部室で遊んどった。", "After school I always hung out in the club room.", ["放課後は：after school", "いつも：always", "部室で：in the club room", "遊んどった。：hung out (Kansai)", "Whole: after school I always hung out in the club room."], ["After school I always hung out in the club room.", "We'd hang out in the club room after class.", "The club room was where I killed time after school."]),
"週刊誌": ("あの人、また週刊誌に撮られとるやん。", "That guy got snapped by a tabloid again.", ["あの人、：that person", "また：again", "週刊誌に撮られとるやん。：got photographed by a tabloid (Kansai)", "Whole: that guy got snapped by a tabloid again."], ["That guy got snapped by a tabloid again.", "The tabloids caught him again.", "Another tabloid photo of that guy."]),
"優等生": ("兄は昔から優等生やった。", "My older brother was always a model student.", ["兄は：my older brother", "昔から：since way back", "優等生やった。：was a model student (Kansai)", "Whole: my older brother was always a model student."], None),
"経営": ("友達がカフェ経営しとる。", "My friend runs a café.", ["友達が：my friend", "カフェ経営しとる。：runs a café (Kansai)", "Whole: my friend runs a café."], ["My friend runs a café.", "My mate owns a café.", "A friend of mine manages a café."]),
"会社員": ("学校出て、普通の会社員になった。", "After finishing school I became a regular office worker.", ["学校出て、：after leaving school", "普通の：ordinary", "会社員になった。：became an office worker", "Whole: after finishing school I became a regular office worker."], ["After finishing school I became a regular office worker.", "I got a normal company job after school.", "I ended up as an ordinary employee."]),
"ざるを得ない": ("雨やったら、やめざるを得ないな。", "If it rains, we'll have no choice but to call it off.", ["雨やったら、：if it rains (Kansai)", "やめざるを得ないな。：we'll have no choice but to stop", "Whole: if it rains, we'll have no choice but to call it off."], ["If it rains, we'll have no choice but to call it off.", "Rain means we'll have to call it off.", "If it rains, stopping is the only option."]),
"株": ("最近、株やっとるねん。", "I've been doing stocks lately.", ["最近、：lately", "株やっとるねん。：I've been doing stocks (Kansai)", "Whole: I've been doing stocks lately."], ["I've been doing stocks lately.", "I'm into stocks these days.", "I've been trading shares recently."]),
"虫取り": ("夏は毎日虫取りしとった。", "Every day in summer I'd go bug catching.", ["夏は：in summer", "毎日：every day", "虫取りしとった。：I'd go bug catching (Kansai)", "Whole: every day in summer I'd go bug catching."], ["Every day in summer I'd go bug catching.", "I caught bugs all summer as a kid.", "Summer meant bug hunting every day."]),
"亡くなる": ("去年、友達のおばあちゃんが亡くなった。", "Last year my friend's grandma passed away.", ["去年、：last year", "友達のおばあちゃんが：my friend's grandma", "亡くなった。：passed away", "Whole: last year my friend's grandma passed away."], ["Last year my friend's grandma passed away.", "My friend's grandma died last year.", "My friend lost his grandma last year."]),
"弱る": ("熱で体が弱っとる。", "My body's weak from a fever.", ["熱で：from a fever", "体が：my body", "弱っとる。：is weakened (Kansai)", "Whole: my body's weak from a fever."], ["My body's weak from a fever.", "This fever's really worn me down.", "I'm run down from the fever."]),
"葬式": ("昨日、友達のおじいちゃんの葬式に行ってきた。", "Yesterday I went to my friend's grandpa's funeral.", ["昨日、：yesterday", "友達のおじいちゃんの葬式に：to my friend's grandpa's funeral", "行ってきた。：went", "Whole: yesterday I went to my friend's grandpa's funeral."], ["Yesterday I went to my friend's grandpa's funeral.", "I was at my friend's grandpa's funeral yesterday.", "Went to a funeral for my friend's grandpa yesterday."]),
"太る": ("最近食べすぎて太ってもうた。", "I've been eating too much lately and put on weight.", ["最近：lately", "食べすぎて：ate too much", "太ってもうた。：ended up putting on weight (Kansai)", "Whole: I've been eating too much lately and put on weight."], ["I've been eating too much lately and put on weight.", "Overeating lately has made me gain weight.", "I've been pigging out and got chubby."]),
}
for c in cards:
    if c["target"] in ("弱る", "糖分", "充実", "一見"):  # front clips didn't verify by ear: keep the written front
        for k in ("video_cut", "video_front", "video_en", "front"): c.pop(k, None)
    if c["target"] in OV:
        s_, t_, sb_, se_ = OV[c["target"]]
        c["sentence"], c["translation"], c["sb"] = s_, t_, sb_
        if se_: c["se"] = se_
json.dump(cards, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(cards), "cards")
