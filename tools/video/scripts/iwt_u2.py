V = dict(key='iwt-u2', title='HTML, CSS and JavaScript', crumb='Semcrasher · IWT · Unit 2', chapters=[
dict(asked=7, title='CSS: syntax aur selectors', short='CSS', q=['u2-q1', 'u2-q6'], slides=[
 dict(k='title', tag='Unit 2 · IWT', h='HTML, CSS aur JavaScript', sub='Ghar ka dhaancha, paint aur dimaag',
  say='IWT की Unit 2 में स्वागत है! आज web page के तीन हिस्से। HTML घर का ढाँचा, CSS उसका paint, और JavaScript उसका दिमाग। CSS इस subject का सबसे repeated topic है, छह बार आ चुका है।'),
 dict(k='example', h='HTML = *dhaancha*, CSS = *paint*', tag='Desi example', say='पहले CSS।', items=[
  dict(t='HTML: deewarein, kamre, darwaze', say='HTML घर का ढाँचा है, दीवारें, कमरे, दरवाज़े।'),
  dict(t='CSS: *paint, furniture, decoration*', say='CSS उसका paint और decoration।'),
  dict(t='Same ghar, naya paint = *bilkul naya look*', say='Same घर को नया paint करो तो बिल्कुल नया look, ढाँचा बदले बिना। CSS यानी Cascading Style Sheets, यही करता है।'),
 ]),
 dict(k='list', h='CSS ka syntax aur selectors', say='Syntax और selectors।', items=[
  dict(t='selector { property: value; }', d='h1 { color: blue; }', say='Syntax: selector, फिर curly brackets में property colon value semicolon। जैसे h1 color blue।'),
  dict(t='Class selector: *dot (.)*', d='Kai elements pe, jaise uniform', say='Class selector dot से लिखते हैं। एक class कई elements पे लग सकती है, जैसे school की uniform।'),
  dict(t='ID selector: *hash (#)*', d='Sirf ek element, jaise Aadhaar', say='ID selector hash से। एक ID सिर्फ़ एक element पे, जैसे Aadhaar number, unique। Priority class से ज़्यादा।'),
  dict(t='Baaki selectors', d='Element, group, universal (*)', say='बाकी selectors के नाम भी लिखो, element, group और universal।'),
 ]),
 dict(k='compare', h='CSS ke 3 types', cols=['Type', 'Kahan likhte', 'Scope'], say='अब CSS के तीन types। इसे school के rules समझो।', items=[
  dict(t='Inline', a='Tag me style=""', b='Ek element (ek bachche ki dress)', say='Inline, tag के अंदर style attribute। सिर्फ़ उस एक element पे, जैसे एक बच्चे को अलग dress।'),
  dict(t='Internal', a='Head me <style>', b='Ek page (ek class ka rule)', say='Internal, head में style tag। एक page पे, जैसे class teacher का rule।'),
  dict(t='External', a='.css file + <link>', b='*Poori site* (school ki rule book)', say='External, अलग CSS file, link से जुड़ी। पूरी site पे, जैसे principal की rule book। Best practice यही।'),
  dict(t='Priority', a='Inline > internal > external', b='Yahi cascading hai', say='और clash हो तो inline जीतता है, फिर internal, फिर external। यही cascading है।'),
 ]),
]),
dict(asked=6, title='HTML tags aur lists', short='HTML & lists', q=['u2-q7', 'u2-q2'], slides=[
 dict(k='list', h='HTML formatting tags', say='HTML formatting tags। WhatsApp में star लगा के bold करते हो ना? HTML में tags से।', items=[
  dict(t='Physical: <b> <i> <u>', d='Sirf look', say='Physical tags, b, i, u, सिर्फ़ look बदलते हैं।'),
  dict(t='Logical: <strong> <em> <mark>', d='Look + matlab (SEO)', say='Logical tags, strong, em, mark। Look भी, meaning भी, Google भी समझता है।'),
  dict(t='<sub> <sup>', d='H₂O, x²', say='Sub और sup, H two O और x square।'),
  dict(t='<h1>–<h6>, <p>, <br>, <hr>, <pre>', d='Structure', say='Headings, paragraph, line break, horizontal line और pre।'),
 ]),
 dict(k='compare', h='HTML ki 3 lists', cols=['List', 'Tag', 'Kab'], say='अब lists।', items=[
  dict(t='Ordered', a='<ol> + <li>, type="1/A/i"', b='Steps, ranking', say='Ordered list, ol, numbered। Type से एक, A या Roman।'),
  dict(t='Unordered', a='<ul> + <li>', b='Order matter nahi', say='Unordered list, ul, bullets।'),
  dict(t='Description', a='<dl> <dt> <dd>', b='Term + matlab, glossary', say='Description list, dl, term और उसका मतलब। Exam में code के साथ output भी दिखाना।'),
 ]),
]),
dict(asked=4, title='JavaScript events aur programs', short='JS events', q=['u2-q3', 'u2-q8', 'u2-q9'], slides=[
 dict(k='example', h='Event = *ghanti dabana*', tag='Desi example', say='अब JavaScript events।', items=[
  dict(t='Koi darwaze ki ghanti dabata hai = *event*', say='कोई दरवाज़े की घंटी दबाता है, ये event है।'),
  dict(t='Andar ghanti bajti hai = *event handler*', say='अंदर घंटी बजती है, ये event handler का काम है।'),
  dict(t='Click, type, load, mouse = sab events', say='Page पे click, type, page load, mouse ले जाना, सब events हैं।'),
 ]),
 dict(k='list', h='Events aur handlers', say='Common events और handler लगाने के तीन तरीके।', items=[
  dict(t='Mouse: onclick, onmouseover', say='Mouse events, onclick, onmouseover।'),
  dict(t='Keyboard: onkeydown, onkeyup', say='Keyboard events।'),
  dict(t='Form: onsubmit, onchange', d='Form validation', say='Form events, onsubmit से form check करना।'),
  dict(t='3 tareeke: attribute, DOM property, *addEventListener*', say='Handler लगाने के तीन तरीके, HTML attribute, DOM property, और addEventListener जो best है।'),
 ]),
 dict(k='flow', h='Program: greatest of three', say='अब program, सबसे बड़ा number। तीन दोस्त, सबसे लंबा ढूंढो।', items=[
  dict(t='Read a, b, c', d='Number() se number banao', say='तीन numbers पढ़ो, और Number से number बनाओ, वरना text की तरह compare होगा।'),
  dict(t='a ≥ b aur a ≥ c?', d='Haan → a', say='a दोनों से बड़ा या बराबर? तो a।'),
  dict(t='Warna b ≥ c?', d='Haan → b, nahi → c', say='वरना b और c में जो बड़ा।'),
  dict(t='innerHTML se dikhao', say='innerHTML से page पे दिखाओ।'),
 ]),
 dict(k='flow', h='Program: Fibonacci series (N25)', say='और N25 वाला Fibonacci। हर number पिछले दो का जोड़, जैसे सीढ़ी चढ़ना।', items=[
  dict(t='a = 0, b = 1', say='a ज़ीरो, b एक से शुरू।'),
  dict(t='Print a', say='a print करो।'),
  dict(t='next = a + b', say='next बराबर a plus b।'),
  dict(t='a = b, b = next', say='फिर a बराबर b, b बराबर next। दोनों आगे खिसक गए।'),
  dict(t='n baar repeat', d='0 1 1 2 3 5 8 13...', say='n बार repeat। Output, ज़ीरो, एक, एक, दो, तीन, पाँच, आठ।'),
 ]),
]),
dict(asked=4, title='DOM aur DSO', short='DOM & DSO', q=['u2-q4'], slides=[
 dict(k='example', h='DOM = *web page ka family tree*', tag='Desi example', say='DOM, Document Object Model।', items=[
  dict(t='Upar dada ji, neeche bachche, phir unke bachche', say='Family tree सोचो, ऊपर दादा जी, नीचे बच्चे।'),
  dict(t='document → html → head, body → tags', say='Browser page को ऐसे ही tree बनाता है। Document, फिर html, फिर head और body।'),
  dict(t='JavaScript kisi bhi branch ko *badal sakta* hai', say='JavaScript इस tree की किसी भी branch को बदल सकता है, getElementById से, बिना page reload के।'),
  dict(t='DSO: data file ko page se *jodna*', say='और DSO, Data Source Object, पुराना तरीका जो CSV या XML file को page के elements से जोड़ देता था। आज इसकी जगह AJAX और fetch।'),
 ]),
]),
dict(asked=2, title='CGI, applets, ActiveX, JavaScript', short='CGI vs JS', q=['u2-q5'], slides=[
 dict(k='compare', h='Dynamic page banane ke tareeke', cols=['Tech', 'Kahan chalta', 'Haal'], say='आख़िरी, dynamic pages के चार तरीके। घर तक खाना पहुँचाने जैसा।', items=[
  dict(t='CGI', a='Server, har request pe naya process', b='Slow, jaise har order pe naya chef', say='CGI, हर request पे server नया program चलाता है। जैसे हर order पे नया chef बुलाना। Slow।'),
  dict(t='Java Applet', a='Browser me JVM plugin', b='Heavy, ab band', say='Applet, घर पे पूरा kitchen भेज दो। भारी, अब band।'),
  dict(t='ActiveX', a='Sirf Windows / IE', b='Risky, system ka poora access', say='ActiveX, सिर्फ़ Windows में, और घर की चाबी भी माँगता है। Risky।'),
  dict(t='JavaScript', a='Har browser me', b='*Winner*: halka, tez, safe', say='JavaScript, हर घर में पहले से रखा microwave। हल्का, तेज़, safe। आज का standard।'),
 ]),
 dict(k='punch', h='Unit 2 *done*. Dhaancha, paint, dimaag: teeno ready.', sub='Programs ek baar khud likh ke dekho', say='Unit 2 ख़त्म! ढाँचा, paint और दिमाग, तीनों ready। Programs एक बार खुद लिख के देखना, exam में हाथ नहीं काँपेगा। All the best!'),
]),
])
