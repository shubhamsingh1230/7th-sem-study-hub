V = dict(key='iwt-u3', title='XML', crumb='Semcrasher · IWT · Unit 3', chapters=[
dict(title='DTD: attributes aur entities', short='DTD', q=['u3-q1', 'u3-q6', 'u3-q7'], slides=[
 dict(k='title', tag='Unit 3 · IWT', h='XML ki duniya', sub='Apne tags, apne rules, aur ek strict rule book',
  say='IWT की Unit 3, XML। XML में tags तुम खुद बनाते हो, पर rules बहुत strict हैं। एक गलती, और पूरी file error। चलो समझते हैं।'),
 dict(k='example', h='DTD = *XML ki rule book*', tag='Desi example', say='सबसे पक्का topic, DTD। पाँच में से पाँच papers।', items=[
  dict(t='University ka answer sheet format: roll no. upar, phir answers', say='University की answer sheet का format सोचो, roll number ऊपर, फिर answers, फिर signature।'),
  dict(t='Format follow nahi kiya = *copy reject*', say='Format follow नहीं किया तो copy reject।'),
  dict(t='DTD bhi batata hai: kaunse tags, kis order me, kaunse attributes', say='DTD भी XML के लिए यही बताता है, कौन से tags, किस order में, कौन से attributes ज़रूरी।'),
 ]),
 dict(k='list', h='DTD ke components', say='Components।', items=[
  dict(t='<!ELEMENT>', d='Tags aur unke bachche: student (name, roll)', say='ELEMENT, कौन से tags और उनके अंदर क्या।'),
  dict(t='<!ATTLIST>', d='Attributes: CDATA, ID; #REQUIRED, #IMPLIED, #FIXED', say='ATTLIST, attributes। Type जैसे CDATA या ID, और default जैसे REQUIRED, IMPLIED, FIXED।'),
  dict(t='<!ENTITY>', d='Shortcut: &college; = SSTC Bhilai', say='ENTITY, shortcut। एक बार college बराबर SSTC भिलाई लिखो, फिर हर जगह ampersand college।'),
  dict(t='? * +', d='0-1, 0 ya zyada, 1 ya zyada', say='और occurrence symbols, question mark ज़ीरो या एक, star ज़ीरो या ज़्यादा, plus एक या ज़्यादा।'),
 ]),
 dict(k='compare', h='Internal vs external DTD', cols=['Point', 'Internal', 'External'], say='Internal और external DTD।', items=[
  dict(t='Kahan', a='XML ke andar DOCTYPE [ ]', b='Alag .dtd file, SYSTEM se', say='Internal XML के अंदर, external अलग dtd file में।'),
  dict(t='Fayda', a='Ek file me sab', b='Kai XML files *share* karein', say='External का फ़ायदा, कई XML files एक ही DTD share करें।'),
 ]),
]),
dict(title='XML vs HTML', short='XML vs HTML', q=['u3-q2'], slides=[
 dict(k='compare', h='HTML = display window, XML = godown register', cols=['Point', 'HTML', 'XML'], say='XML और HTML का फ़र्क। HTML दुकान की display window है, XML godown का register।', items=[
  dict(t='Kaam', a='Data *dikhana*', b='Data *store aur transport*', say='HTML data दिखाता है, XML data store और transport करता है।'),
  dict(t='Tags', a='Pehle se fixed', b='Apne khud banao', say='HTML के tags fixed, XML में अपने tags।'),
  dict(t='Galti', a='Chala leta hai', b='Ek galti = error', say='HTML गलती चला लेता है, XML में एक गलती और error।'),
  dict(t='Case', a='Insensitive', b='Sensitive', say='XML case sensitive है, Name और name अलग।'),
  dict(t='Example', a='<p>Riya 85</p>', b='<marks>85</marks>', say='HTML में बस Riya पचासी दिखता है, XML में computer समझता है कि पचासी marks हैं।'),
 ]),
]),
dict(title='XML file aur well-formed rules', short='XML file', q=['u3-q3'], slides=[
 dict(k='list', h='XML document ke parts', say='XML file के parts, और N25 वाली student record file।', items=[
  dict(t='Prolog', d='<?xml version="1.0"?>', say='Prolog, XML declaration।'),
  dict(t='Root element', d='Sirf ek: <college>', say='Root element, सिर्फ़ एक।'),
  dict(t='Child elements + attributes', d='<student roll="101">', say='अंदर child elements और attributes।'),
  dict(t='Text data', d='<name>Riya</name>', say='और text data।'),
 ]),
 dict(k='exam', h='Well-formed rules', say='Well formed rules, ये पक्के याद रखो।', items=[
  dict(t='Ek hi root element', say='एक ही root element।'),
  dict(t='Har tag band karo', say='हर tag बंद करो।'),
  dict(t='Sahi nesting: jo baad me khula, woh pehle band', say='सही nesting, जो बाद में खुला वो पहले बंद।'),
  dict(t='Attribute values quotes me, case same', say='Attribute values quotes में, और case same। Valid का मतलब, well formed plus DTD या schema follow।'),
 ]),
]),
dict(title='Namespaces aur XML Schema', short='NS & XSD', q=['u3-q4', 'u3-q5'], slides=[
 dict(k='example', h='Namespace = *tag ka surname*', tag='Desi example', say='Namespaces।', items=[
  dict(t='Class me do *Rahul*: teacher bole toh dono khade', say='Class में दो राहुल हैं, teacher राहुल बोले तो दोनों खड़े।'),
  dict(t='Rahul Sharma, Rahul Verma: *confusion khatam*', say='Surname लगा दो, confusion ख़त्म।'),
  dict(t='f:table aur h:table, xmlns:f="URI"', say='XML में भी furniture वाला table और HTML वाला table, prefix लगा दो, f colon table और h colon table, हर prefix एक unique URI से जुड़ा।'),
 ]),
 dict(k='compare', h='DTD vs XML Schema (N25)', cols=['Point', 'DTD', 'XSD'], say='और XML Schema, DTD का smart भाई। N25 में यही comparison पूछा।', items=[
  dict(t='Syntax', a='Alag syntax', b='Khud XML me', say='DTD का अलग syntax, XSD खुद XML में लिखा।'),
  dict(t='Data types', a='Nahi, sab text', b='string, integer, date', say='DTD data type नहीं जानता, XSD जानता है, marks integer होने चाहिए।'),
  dict(t='Restrictions', a='Nahi', b='Haan: marks 0 se 100', say='XSD में limits भी, marks ज़ीरो से सौ।'),
  dict(t='Namespaces', a='Nahi', b='Haan', say='और namespaces support।'),
 ]),
]),
dict(title='XML DOM aur parsers', short='XML DOM', q=['u3-q8'], slides=[
 dict(k='compare', h='DOM vs SAX parser', cols=['Point', 'DOM', 'SAX'], say='आख़िरी, N25 वाला XML DOM। DOM पूरी XML file को memory में tree बना देता है। Parser दो तरह के।', items=[
  dict(t='Kaise', a='Poori file ka tree memory me', b='Line by line, events', say='DOM पूरी किताब खुली रखता है। SAX एक page पढ़ो, पलटो, वापस नहीं।'),
  dict(t='Memory', a='Zyada', b='Kam', say='DOM memory ज़्यादा लेता है, SAX कम।'),
  dict(t='Edit', a='Haan: add, change, delete', b='Sirf padhna', say='DOM से edit कर सकते हो, SAX सिर्फ़ पढ़ता है।'),
  dict(t='Kab', a='Chhoti file, editing', b='Badi file, fast reading', say='छोटी file और editing के लिए DOM, बहुत बड़ी file के लिए SAX।'),
 ]),
 dict(k='punch', h='Unit 3 *done*. Rules follow karo, valid raho.', sub='XML + DTD ka ek example khud likh ke dekho', say='Unit 3 ख़त्म! XML की तरह exam में भी rules follow करो, valid रहो। एक XML plus DTD example खुद लिख के देखना। All the best!'),
]),
])
