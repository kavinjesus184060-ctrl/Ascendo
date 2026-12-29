"""Long-form content for the Motivational, Money, Trading and Car category pages.
THEMES: (title, short text, [poster slugs])   SECTIONS: HTML prose   FAQ: (question, answer HTML)
"""

def P(slug, label):
    return f'<a href="/posters/{slug}/">{label}</a>'

CONTENT = {
  "motivation": dict(
    themes=[
      ("Discipline & consistency", "For the days motivation doesn't show up. Reminders that small, repeated effort is what wins.",
       ["no-days-off", "not-by-force", "again-gain", "keep-hammering"]),
      ("Courage to start", "For overthinkers, career changers and anyone waiting for the perfect moment.",
       ["dont-think-start", "the-path-appears", "time-wont-wait", "comfort-is-a-cage"]),
      ("Comebacks & resilience", "For hard seasons, failed exams and fresh starts. Proof that setbacks aren't the end.",
       ["broken-not-finished", "pressure-makes-diamonds", "endure", "dont-stop-now"]),
      ("Focus & self-competition", "For deep work, study sessions and personal bests. The only person to beat is yesterday's you.",
       ["focus", "you-vs-you", "who-you-could-be", "progress-over-perfection"]),
      ("Stand out & go all in", "For people who refuse to follow the herd and play to win.",
       ["dont-follow-the-crowd", "burn-the-boats", "play-to-win", "stay-hungry"]),
      ("The work nobody sees", "For the long grind behind every result, and doing it yourself.",
       ["what-they-see-what-it-took", "nobody-is-coming", "keep-hammering", "endure"]),
    ],
    sections=f"""
<h2>What makes a motivational poster actually work</h2>
<p>A poster you stop noticing after a week is just decoration. The ones that keep working have three things in common, and every ASCENDO design is built around them:</p>
<ul>
  <li><strong>One idea, readable from across the room.</strong> Two to five words, big and bold. You get the message in a single glance, even half-asleep at 6 a.m.</li>
  <li><strong>A picture that tells the story.</strong> A golden fish swimming away from the crowd, a boulder splitting after hundreds of blows. Images stick in memory far longer than plain quotes.</li>
  <li><strong>The right spot.</strong> Hang it where your eyes go when you lose focus: just above your desk, opposite your bed, or facing the bench at the gym.</li>
</ul>

<h2>Motivational posters by room</h2>
<h3>Study room and desk</h3>
<p>Choose calm, dark designs you can look at for hours without strain. {P("focus", "Focus.")} sits perfectly above a monitor, {P("time-wont-wait", "Time Won't Wait.")} keeps exam season honest, and {P("not-by-force", "Not by Force.")} is a quiet reminder that daily revision beats last-minute cramming. Read more in our guide to <a href="/blog/motivational-posters-for-study-room/">motivational posters for your study room</a>.</p>
<h3>Gym and home workout corner</h3>
<p>Go bold and gritty. {P("you-vs-you", "You vs You.")}, {P("no-days-off", "No Days Off.")} and {P("stay-hungry", "Stay Hungry.")} are built for the last rep, and {P("endure", "Endure.")} suits martial arts and boxing spaces.</p>
<h3>Bedroom, hostel and PG rooms</h3>
<p>The poster opposite your bed is the first thing you see every morning, so make it count. {P("who-you-could-be", "Who You Could Be.")} is a powerful nudge to put the phone down, {P("comfort-is-a-cage", "Comfort Is a Cage.")} pushes you out of the routine, and {P("dont-follow-the-crowd", "Don't Follow the Crowd.")} is our most cinematic piece. A4 posters are light, so removable strips work well in rented rooms.</p>
<h3>Office, coaching centre and team spaces</h3>
<p>{P("what-they-see-what-it-took", "What They See. What It Took.")} and {P("keep-hammering", "Keep Hammering.")} celebrate effort, which is perfect for teams, classrooms and coaching centres. For bulk orders, message us on WhatsApp.</p>

<h2>How to style a motivational poster wall</h2>
<ul>
  <li><strong>The row of three:</strong> three A4 posters side by side, about 5 cm apart, tops in one straight line. It fits above most desks and single beds, and it's exactly our <strong>any 3 for ₹399 with free delivery</strong> offer.</li>
  <li><strong>The 2×2 grid:</strong> four posters in a square for a bigger empty wall.</li>
  <li><strong>Mix moods carefully:</strong> keep dark cinematic posters together, or bold colour designs ({P("progress-over-perfection", "Progress Over Perfection.")}, {P("dont-stop-now", "Don't Stop Now.")}, {P("dont-think-start", "Don't Think. Start.")}) together. Mixing both styles in one row looks busy.</li>
  <li><strong>Height:</strong> hang the centre at about 145–150 cm from the floor, or 20–25 cm above a desk.</li>
  <li><strong>Frames:</strong> posters come unframed and fit any A4 frame. Thin black frames suit every design. See our <a href="/blog/a4-poster-size-guide/">A4 poster size guide</a>.</li>
</ul>

<h2>Motivational posters as gifts</h2>
<p>A poster is a gift people see every day, for a fraction of the price of most presents.</p>
<ul>
  <li><strong>Before exams:</strong> {P("focus", "Focus.")} or {P("dont-stop-now", "Don't Stop Now.")}</li>
  <li><strong>For a gym friend:</strong> {P("you-vs-you", "You vs You.")} or {P("no-days-off", "No Days Off.")}</li>
  <li><strong>For someone going through a hard time:</strong> {P("broken-not-finished", "Broken. Not Finished.")}</li>
  <li><strong>New job or new city:</strong> {P("the-path-appears", "The Path Appears.")} or {P("comfort-is-a-cage", "Comfort Is a Cage.")}</li>
</ul>

<h2>Delivered across Tamil Nadu</h2>
<p>Every poster is A4 (210 × 297 mm), printed in rich colour and packed flat. We deliver anywhere in Tamil Nadu, usually in 2–4 days in Chennai and 4–7 days elsewhere: ₹40 for 1–2 posters, free for 3 or more. See our <a href="/shipping/">shipping policy</a>, or read about <a href="/wall-posters-chennai/">wall posters in Chennai</a>.</p>""",
    faq=[
      ("Which motivational poster is best for a study room?",
       f"For a desk or study room, {P('focus', 'Focus.')}, {P('time-wont-wait', 'Time Won&#39;t Wait.')} and {P('not-by-force', 'Not by Force.')} work best: calm colours and a clear message about starting and staying consistent."),
      ("Which posters suit a gym?",
       f"{P('you-vs-you', 'You vs You.')}, {P('no-days-off', 'No Days Off.')}, {P('stay-hungry', 'Stay Hungry.')} and {P('endure', 'Endure.')} are made for gyms and workout corners."),
      ("Are these designs original?",
       "Yes. Every poster is designed by ASCENDO around one story and one message, so you won't find the same designs at street poster stalls."),
      ("Can I mix motivational and money posters in the any 3 offer?",
       "Yes. Any 3 posters from any collection cost ₹399 with free delivery across Tamil Nadu. The cart applies the price automatically."),
    ],
  ),

  "money": dict(
    themes=[
      ("Think like an owner", "For founders, freelancers and anyone building something of their own.",
       ["think-like-an-owner", "plan-build-empire", "build-dont-beg", "protect-the-goose"]),
      ("Build it step by step", "For the long game: no shortcuts, strong foundations, steady progress.",
       ["no-elevator-to-wealth", "start-small", "build-on-rock", "invest-in-yourself"]),
      ("Quiet hustle", "For people who'd rather let results do the talking.",
       ["stack-quietly", "earn-while-you-sleep", "plan-build-empire", "think-like-an-owner"]),
      ("Honest & funny money posters", "Relatable designs that start conversations on any desk or shop counter.",
       ["same-money-different-future", "fix-the-leaks", "overspending", "save-invest-repeat"]),
    ],
    sections=f"""
<h2>Money posters that motivate, not lecture</h2>
<p>These designs are about ambition: building, owning, levelling up and playing the long game. They're made to keep you hungry every working day, whether you run a shop, a startup or a side hustle, or you're a student with big plans. (They're wall art, not financial advice.)</p>
<ul>
  <li><strong>Premium look:</strong> deep black, gold and bold colour that suit client-facing offices and shops.</li>
  <li><strong>One clear idea each:</strong> a golden chess king among fallen pawns, a staircase made of coins, a castle of gold washed away by a wave.</li>
  <li><strong>Built to be noticed:</strong> customers, clients and teammates read them in a glance.</li>
</ul>

<h2>Money posters by space</h2>
<h3>Office and startup</h3>
<p>{P("think-like-an-owner", "Think Like an Owner.")} is the classic founder poster, {P("plan-build-empire", "Plan. Build. Empire.")} brings epic energy to a meeting room, and {P("build-dont-beg", "Build. Don't Beg.")} speaks to first-generation entrepreneurs.</p>
<h3>Shop counter and reception</h3>
<p>Behind the counter, a poster quietly tells customers you mean business. {P("no-elevator-to-wealth", "No Elevator to Wealth.")} and {P("build-on-rock", "Build on Rock.")} look premium in black and gold, and the funny ones like {P("overspending", "Overspending.")} get people talking while they wait.</p>
<h3>Home office and work-from-home desk</h3>
<p>{P("earn-while-you-sleep", "Earn While You Sleep.")} and {P("start-small", "Start Small.")} keep long-term goals in front of you during busy days.</p>
<h3>Student rooms and young earners</h3>
<p>{P("stack-quietly", "Stack Quietly.")} and {P("invest-in-yourself", "Invest in Yourself.")} suit a bedroom or hostel wall, a reminder that skills and patience pay off.</p>

<h2>How to style a money poster wall</h2>
<ul>
  <li><strong>The black-and-gold trio:</strong> {P("think-like-an-owner", "Think Like an Owner.")}, {P("no-elevator-to-wealth", "No Elevator to Wealth.")} and {P("start-small", "Start Small.")} in a row look like one premium set, and cost ₹399 together with free delivery.</li>
  <li><strong>The bold-colour trio:</strong> {P("build-dont-beg", "Build. Don't Beg.")}, {P("stack-quietly", "Stack Quietly.")} and {P("overspending", "Overspending.")} for a younger, streetwear-style wall.</li>
  <li><strong>Frames:</strong> black or gold A4 frames make dark designs look like gallery art. Keep 5 cm between frames.</li>
</ul>

<h2>Money posters as gifts</h2>
<ul>
  <li><strong>Shop or business opening:</strong> {P("build-dont-beg", "Build. Don't Beg.")} or {P("plan-build-empire", "Plan. Build. Empire.")}</li>
  <li><strong>New job or promotion:</strong> {P("think-like-an-owner", "Think Like an Owner.")}</li>
  <li><strong>A friend starting freelancing or a side hustle:</strong> {P("earn-while-you-sleep", "Earn While You Sleep.")} or {P("start-small", "Start Small.")}</li>
  <li><strong>Startup team:</strong> a set of three for the office wall. Ask us about bulk orders on WhatsApp.</li>
</ul>

<h2>Delivered across Tamil Nadu</h2>
<p>Every poster is A4 (210 × 297 mm), printed in rich colour and packed flat. We deliver anywhere in Tamil Nadu, usually in 2–4 days in Chennai and 4–7 days elsewhere: ₹40 for 1–2 posters, free for 3 or more. See our <a href="/shipping/">shipping policy</a>, or read about <a href="/wall-posters-chennai/">wall posters in Chennai</a>.</p>""",
    faq=[
      ("Which money poster is best for an office?",
       f"{P('think-like-an-owner', 'Think Like an Owner.')} and {P('plan-build-empire', 'Plan. Build. Empire.')} are made for offices and startups. Both have a premium, serious look that works in front of clients."),
      ("What's a good poster gift for a shop opening?",
       f"{P('build-dont-beg', 'Build. Don&#39;t Beg.')}, {P('no-elevator-to-wealth', 'No Elevator to Wealth.')} and {P('build-on-rock', 'Build on Rock.')} make thoughtful, affordable opening gifts."),
      ("Are these posters financial advice?",
       "No. They're wall art designed to motivate and inspire ambition. For financial decisions, please speak to a qualified professional."),
      ("Can I mix money and motivational posters in the any 3 offer?",
       "Yes. Any 3 posters from any collection cost ₹399 with free delivery across Tamil Nadu. The cart applies the price automatically."),
      ("Do you take bulk orders for offices?",
       "Yes. Message us on WhatsApp with the designs and quantity, and we'll arrange it."),
    ],
  ),

  "trading": dict(
    themes=[
      ("Read single candles", "For beginners. Learn the parts of a candle first, then the patterns made of one, two or three candles.",
       ["candlestick-basics", "bullish-candlestick-patterns", "bearish-candlestick-patterns"]),
      ("Read the whole chart", "For the bigger picture: direction, levels and the shapes that form over many candles.",
       ["trend-basics", "reversal-chart-patterns", "continuation-chart-patterns"]),
    ],
    sections=f"""
<h2>Trading charts you can read from your chair</h2>
<p>Many trading posters squeeze dozens of tiny patterns onto one sheet. Ours keep to eight or nine per A4 poster, with big names, labelled levels and real candle shapes, so a quick glance is enough.</p>
<ul>
  <li><strong>Drawn to the textbook rules:</strong> each candle and chart pattern is plotted from exact points, not sketched by hand.</li>
  <li><strong>Bullish and bearish side by side:</strong> every pattern has its mirror image, which makes both easier to remember.</li>
  <li><strong>No clutter:</strong> no company names, no real prices and no buy or sell calls.</li>
</ul>

<h2>Which chart should you start with?</h2>
<h3>New to charts</h3>
<p>Begin with {P("candlestick-basics", "Candlestick Basics")} to learn open, close, high and low. Then add {P("trend-basics", "Trend Basics")} for support, resistance and breakouts.</p>
<h3>Learning candlestick patterns</h3>
<p>{P("bullish-candlestick-patterns", "Bullish Candlestick Patterns")} and {P("bearish-candlestick-patterns", "Bearish Candlestick Patterns")} are designed as a pair. Hang them next to each other and each pattern lines up with its opposite.</p>
<h3>Learning chart patterns</h3>
<p>{P("reversal-chart-patterns", "Reversal Chart Patterns")} covers double tops, head and shoulders and wedges. {P("continuation-chart-patterns", "Continuation Chart Patterns")} covers flags, pennants, triangles and the cup and handle.</p>

<h2>How to set up a trading wall</h2>
<ul>
  <li><strong>Above the monitor:</strong> three charts in a row at eye level, about 5 cm apart.</li>
  <li><strong>Full set:</strong> two rows of three, with the candle charts on top and the pattern charts below.</li>
  <li><strong>Frames:</strong> thin black A4 frames suit the dark background. Matte glass or no glass cuts screen glare.</li>
</ul>

<h2>Please read</h2>
<p>These posters are wall art and general learning aids. They are not investment advice or a recommendation to buy or sell anything. Patterns can and do fail, and trading involves the risk of losing money. For financial decisions, speak to a SEBI-registered adviser.</p>

<h2>Delivered across Tamil Nadu</h2>
<p>Every chart is A4 (210 × 297 mm), printed in full colour and packed flat. Delivery is ₹40 for 1–2 posters and free for 3 or more, usually 2–4 days in Chennai and 4–7 days elsewhere. See our <a href="/shipping/">shipping policy</a>.</p>""",
    faq=[
      ("Are these charts investment advice?",
       "No. They are for decoration and general learning. They don't recommend any trade, and no pattern guarantees a result."),
      ("Which patterns are included?",
       "Across the six charts: 18 bullish and bearish candlestick patterns, 16 reversal and continuation chart patterns, eight basic candle types and eight trend basics panels."),
      ("Can I read the patterns at A4 size?",
       "Pattern names are large and each sheet has only eight or nine patterns. Smaller labels are best read at desk distance, so hang the charts near your screen."),
      ("How much is the full set of trading charts?",
       "All six charts together cost ₹700 with free delivery across Tamil Nadu. Add one of each to your cart and the price applies automatically."),
      ("Can I mix trading charts with other posters in the any 3 offer?",
       "Yes. Any 3 posters from any collection cost ₹399 with free delivery across Tamil Nadu. The cart applies the price automatically."),
      ("Is the watermark printed on the poster?",
       "No. The logo and website name appear only on the pictures shown online. Your printed poster comes without them."),
    ],
  ),

  "cars": dict(
    themes=[
      ("Night drives", "Rain, neon and headlights. Made for gaming setups and bedrooms with warm or coloured lighting.",
       ["gt-r-car-poster", "m2-car-poster", "silvia-car-poster-set"]),
      ("Golden hour", "Warm red and orange skies that also look good in daylight.",
       ["supra-car-poster", "gt3-rs-car-poster", "g-wagon-car-poster-set"]),
      ("Loud and proud", "Bright paint, tyre smoke and lava for a wall that needs energy.",
       ["huracan-car-poster", "charger-car-poster", "aventador-car-poster-set"]),
    ],
    sections=f"""
<h2>One car across three or five sheets</h2>
<p>A split set is a single picture cut into separate A4 sheets that hang side by side. You get the look of a large panoramic print, but every sheet is standard A4, so it packs flat and fits ordinary frames.</p>
<table>
  <thead><tr><th>Choose</th><th>Size on the wall</th><th>Price</th></tr></thead>
  <tbody>
    <tr><td>Single poster</td><td>21 × 29.7 cm</td><td><span data-price>₹149</span></td></tr>
    <tr><td>Set of 3</td><td>about 65 × 30 cm</td><td><span data-set-price="3">₹399</span>, free delivery</td></tr>
    <tr><td>Set of 5</td><td>about 110 × 30 cm</td><td><span data-set-price="5">₹549</span>, free delivery</td></tr>
  </tbody>
</table>
<p>The wall sizes include a gap of roughly 1 cm between sheets.</p>

<h2>Which one fits your wall?</h2>
<ul>
  <li><strong>Above a bed or sofa:</strong> a set of 5 such as {P("911-gt3-rs-car-poster-set", "911 GT3 RS")} or {P("bmw-m4-car-poster-set", "BMW M4")}. Leave 15–20 cm above the headboard.</li>
  <li><strong>Above a desk or monitor:</strong> a set of 3 such as {P("silvia-car-poster-set", "Silvia")} or {P("mustang-car-poster-set", "Mustang")}.</li>
  <li><strong>Small walls, doors and cupboards:</strong> single posters. {P("gt-r-car-poster", "GT-R")}, {P("supra-car-poster", "Supra")} and {P("m2-car-poster", "M2")} hang well in a row.</li>
</ul>

<h2>How to hang a split set</h2>
<ol>
  <li>Lay the sheets on the floor in order, left to right.</li>
  <li>Start with the middle sheet at eye level and check it with a phone spirit level.</li>
  <li>Add the sheets on each side with the same small gap, keeping the top edges in one line.</li>
</ol>

<h2>About the cars</h2>
<p>These are digital artworks for fans, not official merchandise. ASCENDO is not connected with, sponsored by or approved by any car maker, and car names belong to their owners. {P("fearless-car-poster-set", "Fearless")} and {P("no-limits-car-poster-set", "No Limits")} show cars we invented.</p>""",
    faq=[
      ("What do I get in a set of 3 or 5?",
       "Three or five separate A4 sheets that join into one wide picture. They come unframed, packed flat."),
      ("How big is a split set on the wall?",
       "A set of 3 is about 65 cm wide and a set of 5 is about 110 cm wide, with a gap of around 1 cm between sheets. Both are about 30 cm tall."),
      ("How much do the car posters cost?",
       "Single A4 car posters are ₹149 each, or any 3 for ₹399. A set of 3 split poster is ₹399 and a set of 5 is ₹549. Split sets always have free delivery in Tamil Nadu."),
      ("Do split sets count toward the any 3 offer?",
       "No. A split set already has its own set price. Single car posters do count, and you can mix them with motivational, money and trading posters."),
      ("Are these official car-brand posters?",
       "No. They are fan-style digital artworks. ASCENDO is not connected with or approved by any car maker."),
      ("Is the watermark printed on the poster?",
       "No. The logo and website name appear only on the pictures shown online. Your printed poster comes without them."),
    ],
  ),
}
