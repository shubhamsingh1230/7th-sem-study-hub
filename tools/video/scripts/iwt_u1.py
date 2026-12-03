V = dict(key='iwt-u1', title='Internet, protocols and addressing', crumb='Semcrasher · IWT · Unit 1', chapters=[
dict(asked=6, title='IP addresses aur classes', short='IP classes', q=['u1-q1', 'u1-q6'], slides=[
 dict(k='title', tag='Unit 1 · Internet & Web Technology', h='Internet, *protocols* aur addressing', sub='Internet ka address system, delivery boys aur building ke floors', chips=['IP classes', 'IPv4 vs IPv6', 'TCP vs UDP', 'Three-tier', 'DNS, JSP/ASP'], i='globe',
  say='IWT की Unit 1 में स्वागत है। आज समझेंगे कि internet पे हर device का पता कैसे होता है, data कैसे पहुँचता है, और websites कैसे बनती हैं। सब कुछ रोज़ की ज़िंदगी से।'),
 dict(k='example', h='IP address = *internet pe ghar ka pata*', i='map-pin', tag='Desi example', say='सबसे पक्का topic, IP address की classes। पाँच में से पाँच papers में।', items=[
  dict(t='Jaise *Sector 6, Street 12, House 4*', say='जैसे तुम्हारा पता होता है, सेक्टर छह, street बारह, house चार।'),
  dict(t='IPv4: *192.168.1.10*, 4 hisse, har hissa 0 se 255', say='वैसे ही IPv4 address में चार हिस्से, हर हिस्सा ज़ीरो से दो सौ पचपन। कुल बत्तीस bits।'),
  dict(t='Do part: *network* (colony) + *host* (ghar)', say='इसके दो part, network यानी कौन सी colony, और host यानी कौन सा घर।'),
 ]),
 dict(k='compare', h='IP address ki *classes*', cols=['Class', 'Pehla number', 'Kiske liye'], say='अब classes। पहला number देख के class पहचानो।', items=[
  dict(t='A', a='1 – 126', b='Badi companies, crore devices, mask 255.0.0.0', say='Class A, एक से एक सौ छब्बीस। बहुत कम networks, पर हर network में करोड़ों devices। बड़ी companies।'),
  dict(t='B', a='128 – 191', b='Medium, universities, mask 255.255.0.0', say='Class B, एक सौ अट्ठाईस से एक सौ इक्यानवे। Medium networks, जैसे universities।'),
  dict(t='C', a='192 – 223', b='Chhote office, college lab, 254 devices', say='Class C, एक सौ बानवे से दो सौ तेईस। छोटे networks, जैसे college की lab।'),
  dict(t='D', a='224 – 239', b='Multicast, live streaming', say='Class D, multicast, एक साथ कई devices को data।'),
  dict(t='E', a='240 – 255', b='Research ke liye reserved', say='Class E, research के लिए reserved। और याद रखना, एक सौ सत्ताईस loopback है, यानी मेरा ही computer।'),
 ]),
 dict(k='compare', h='IPv4 vs *IPv6*', cols=['Point', 'IPv4', 'IPv6'], say='अब IPv4 और IPv6। IPv4 को पुरानी चार digit वाली गाड़ी number plate समझो। गाड़ियाँ इतनी बढ़ गईं कि numbers ख़त्म हो गए।', items=[
  dict(t='Bits', a='32', b='128', say='IPv4 बत्तीस bits, IPv6 एक सौ अट्ठाईस bits।'),
  dict(t='Format', a='Dots, decimal', b='Colons, hex: 2001:db8::1', say='IPv4 dots और decimal, IPv6 colons और hexadecimal।'),
  dict(t='Addresses', a='~4.3 billion, khatam', b='Lagbhag unlimited', say='IPv4 में लगभग चार सौ तीस करोड़, जो ख़त्म हो गए। IPv6 में इतने कि हर bulb को अपना address मिल जाए।'),
  dict(t='Kyun IPv6 behtar', a='NAT chahiye', b='Simple header, IPsec, auto-config', say='IPv6 क्यों बेहतर? Simple header, security built in, device खुद अपना address बना लेता है, और NAT की ज़रूरत नहीं।'),
 ]),
]),
dict(asked=4, title='TCP vs UDP', short='TCP vs UDP', q=['u1-q2', 'u1-q7', 'u1-q8'], slides=[
 dict(k='example', h='TCP = *Speed Post*, UDP = *pamphlet*', i='package', tag='Desi example', say='अब TCP और UDP।', items=[
  dict(t='TCP: address confirm, har parcel ka number, *receipt*, kho gaya toh dobara', say='TCP Speed Post है। पहले address confirm, हर parcel का number, पहुँचने पे receipt, खो गया तो दोबारा। पक्का, पर थोड़ा slow।'),
  dict(t='UDP: auto se *pamphlet phenkna*', say='UDP auto से pamphlet फेंकना है। फेंक दिए, किसी को मिला या नहीं, कोई tension नहीं। बहुत तेज़, पर guarantee नहीं।'),
 ]),
 dict(k='compare', h='TCP vs *UDP*', cols=['Point', 'TCP', 'UDP'], say='Table, पाँच papers में चार बार आया।', items=[
  dict(t='Connection', a='3-way handshake: SYN, SYN-ACK, ACK', b='Connectionless', say='TCP पहले three way handshake करता है, SYN, SYN ACK, ACK। UDP सीधा भेज देता है।'),
  dict(t='Reliable', a='Haan, ack + retransmit', b='Nahi', say='TCP reliable, acknowledgement और retransmit। UDP नहीं।'),
  dict(t='Order', a='Sequence numbers se sahi order', b='Guarantee nahi', say='TCP sequence numbers से सही order रखता है।'),
  dict(t='Header', a='20 bytes', b='8 bytes, 4 fields', say='TCP header बीस bytes, UDP सिर्फ़ आठ bytes, चार fields: source port, destination port, length, checksum।'),
  dict(t='Use', a='Web, email, banking', b='Video call, games, DNS', say='TCP web, email, banking के लिए। UDP video call, online games, DNS के लिए, जहाँ एक packet छूट जाए तो चलेगा, delay नहीं चलेगा।'),
 ]),
 dict(k='flow', h='TCP/IP ki *4 layers*', say='और TCP IP suite की चार layers। इसे चिट्ठी भेजने जैसा समझो।', items=[
  dict(t='Application', d='HTTP, FTP, SMTP, DNS: kya bhejna', say='Application layer, चिट्ठी लिखना। HTTP, FTP, SMTP, DNS।'),
  dict(t='Transport', d='TCP / UDP: kaise safely', say='Transport layer, envelope और tracking। TCP या UDP।'),
  dict(t='Internet', d='IP, ICMP, ARP: kaunsa raasta', say='Internet layer, post office रास्ता चुनता है। IP।'),
  dict(t='Network access', d='Ethernet, WiFi: asli wire', say='Network access layer, ट्रक जो असल में ले जाता है। Ethernet, WiFi।'),
 ]),
]),
dict(asked=4, title='Three-tier architecture', short='Three-tier', q=['u1-q3'], slides=[
 dict(k='flow', h='Three-tier = *restaurant*', say='Three tier web architecture। इसे restaurant समझो।', items=[
  dict(t='Presentation tier', d='Browser: HTML, CSS, JS = table aur menu', say='Presentation tier, customer table पे menu देखता है। यानी browser, HTML, CSS, JavaScript।'),
  dict(t='Application tier', d='Server: business logic = kitchen', say='Application tier, kitchen जहाँ order process होता है। Web server, PHP, Java, Node।'),
  dict(t='Data tier', d='Database: MySQL, Oracle = store room', say='Data tier, store room। Database, MySQL, Oracle। Customer कभी सीधे store room में नहीं जाता।'),
 ]),
 dict(k='list', h='Three-tier ke *fayde*', say='फ़ायदे।', items=[
  dict(t='Security', d='Database seedha internet pe nahi', i='shield', say='Security, database सीधा internet पे नहीं।'),
  dict(t='Scalability', d='Traffic badhe toh sirf servers badhao', i='trending-up', say='Scalability, result वाले दिन traffic बढ़े तो सिर्फ़ servers बढ़ाओ।'),
  dict(t='Maintenance aasaan', d='Design ya logic alag alag badlo', i='wrench', say='Maintenance आसान, design और logic अलग अलग बदलो।'),
  dict(t='Reuse', d='Ek logic web + mobile dono', i='repeat', say='और एक ही logic web और mobile app दोनों use करें।'),
 ]),
]),
dict(asked=3, title='DNS', short='DNS', q=['u1-q5'], slides=[
 dict(k='example', h='DNS = *internet ki phonebook*', i='book-user', tag='Desi example', say='DNS, Domain Name System।', items=[
  dict(t='Phone me dost ka *naam* save, number yaad nahi', say='तुम्हारे phone में दोस्तों के नाम save हैं, number याद नहीं रखते।'),
  dict(t='Tum likhte ho *google.com*', say='वैसे ही तुम google dot com लिखते हो।'),
  dict(t='DNS use *IP address* me badalta hai', say='DNS उसे IP address में बदल देता है, क्योंकि computer सिर्फ़ numbers समझते हैं।'),
 ]),
 dict(k='flow', h='Naam *resolve kaise hota hai*', say='Resolution के steps।', items=[
  dict(t='Browser cache', say='पहले अपना cache देखो।'),
  dict(t='Resolver (ISP)', say='नहीं मिला तो ISP का resolver।'),
  dict(t='Root server', d='".com kahan hai"', say='Root server बताता है dot com कहाँ है।'),
  dict(t='TLD server', d='"google.com kahan hai"', say='TLD server बताता है google dot com कहाँ है।'),
  dict(t='Authoritative', d='Asli IP', say='Authoritative server असली IP देता है, और answer cache हो जाता है।'),
 ]),
]),
dict(asked=2, title='JSP, ASP aur J2EE', short='JSP / ASP', q=['u1-q4'], slides=[
 dict(k='compare', h='Server-side *kitchens*', cols=['Point', 'JSP / J2EE', 'ASP'], say='आख़िरी topic, N25 में आया, JSP, ASP और J2EE। College portal पे हर student को अपना result दिखता है। ये page server पे तुरंत बनता है। ये technologies वही kitchen हैं।', items=[
  dict(t='Company', a='Sun / Oracle (Java)', b='Microsoft', say='JSP और J2EE Java वाली, Oracle की। ASP Microsoft की।'),
  dict(t='Kaise', a='HTML me Java, servlet ban ke chalta', b='HTML + VBScript, IIS pe', say='JSP में HTML के अंदर Java, पहली बार servlet बन के compile होता है। ASP में HTML के साथ VBScript, IIS server पे।'),
  dict(t='Platform', a='Koi bhi', b='Mainly Windows (ASP.NET naya)', say='JSP कहीं भी चलता है, classic ASP mainly Windows पे। नया version ASP dot NET है।'),
  dict(t='J2EE', a='Badi enterprise apps: servlets, JSP, EJB, JDBC', b='—', say='और J2EE पूरा Java का platform है बड़ी applications के लिए, जैसे banking। JSP उसी का एक हिस्सा है। यानी JSP kitchen, J2EE पूरा hotel।'),
 ]),
 dict(k='punch', h='Unit 1 *done*. Internet ka pata, delivery aur kitchen, sab clear.', sub='Notes me har topic ka table aur diagram hai', say='Unit 1 ख़त्म! Internet का पता, delivery और kitchen, सब clear। Notes में tables ज़रूर देखो, IWT में table से marks पक्के। All the best!'),
]),
])
