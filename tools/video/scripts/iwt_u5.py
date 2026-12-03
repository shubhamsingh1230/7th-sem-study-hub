V = dict(key='iwt-u5', title='Website hosting and internet services', crumb='Semcrasher · IWT · Unit 5', chapters=[
dict(title='Website hosting', short='Hosting', q=['u5-q1', 'u5-q6'], slides=[
 dict(k='title', tag='Unit 5 · IWT', h='Hosting aur internet services', sub='Website ki dukaan kholna, files bhejna, door se login',
  say='IWT की last unit! आज website की दुकान खोलेंगे, files भेजेंगे, और दूर के computer पे login करेंगे। सबसे आसान unit, पूरे marks लेने हैं।'),
 dict(k='flow', h='Website host karna = *dukaan kholna*', say='Website host करना दुकान खोलने जैसा है।', items=[
  dict(t='Site banao', d='Maal tayyar', say='पहले site बनाओ, माल तैयार।'),
  dict(t='Domain register', d='Dukaan ka naam', say='Domain register करो, दुकान का नाम, जैसे semcrasher dot in।'),
  dict(t='Hosting plan', d='Kiraye ki jagah', say='Hosting plan, किराए की जगह।'),
  dict(t='DNS point', d='Board lagao', say='DNS से domain को server से जोड़ो, board लगाओ।'),
  dict(t='Upload + SSL', d='Maal rakho, taala lagao', say='FTP से files upload, और SSL यानी ताला।'),
  dict(t='Test + launch', d='Udghatan', say='Test करो और launch, उद्घाटन!'),
 ]),
 dict(k='compare', h='Hosting ke types', cols=['Type', 'Kya', 'Kiske liye'], say='Hosting के types।', items=[
  dict(t='Shared', a='Ek server, kai sites', b='Chhoti sites, sasta', say='Shared, एक server पे कई sites, सस्ता, जैसे hostel का कमरा share करना।'),
  dict(t='VPS', a='Virtual hissa', b='Zyada control', say='VPS, अपना virtual हिस्सा।'),
  dict(t='Dedicated', a='Poora server tumhara', b='Badi sites, mehenga', say='Dedicated, पूरा server तुम्हारा, पूरा flat।'),
  dict(t='Cloud', a='Kai servers, auto scale', b='Traffic upar-neeche', say='Cloud, ज़रूरत के हिसाब से बढ़ता घटता।'),
 ]),
 dict(k='list', h='Planning, hosting, maintenance', say='और planning और maintenance भी, क्योंकि website एक बार का काम नहीं।', items=[
  dict(t='Planning', d='Purpose, audience, content, sitemap, design', say='Planning, purpose, audience, content, sitemap, design।'),
  dict(t='Hosting', d='Domain, plan, DNS, upload, SSL', say='Hosting, जो अभी देखा।'),
  dict(t='Maintenance', d='Updates, backups, security, *domain renewal*', say='Maintenance, updates, backups, security, और domain renewal, वरना site गायब!'),
 ]),
]),
dict(title='FTP aur FTP servers', short='FTP', q=['u5-q2', 'u5-q7'], slides=[
 dict(k='example', h='FTP = *do darwaze wali dukaan*', tag='Desi example', say='FTP, File Transfer Protocol।', items=[
  dict(t='Ek counter pe *baat* (port 21: commands)', say='एक counter पे बात होती है, ये port इक्कीस, control connection, commands।'),
  dict(t='Doosre darwaze se *maal* (port 20: data)', say='सामान दूसरे दरवाज़े से आता है, port बीस, data connection।'),
  dict(t='Active vs passive: passive firewall-friendly', say='Active mode में server data connection खोलता है, passive में client, जो firewall के साथ बेहतर।'),
 ]),
 dict(k='compare', h='FTP servers ke types', cols=['Type', 'Kya', 'Security'], say='FTP servers के types, N25 में भी आया।', items=[
  dict(t='Anonymous', a='Koi bhi login', b='Zero, khula godown', say='Anonymous, कोई भी, खुला गोदाम।'),
  dict(t='Password', a='User + password', b='Password plain text me!', say='Password वाला, पर password plain text में जाता है।'),
  dict(t='FTPS', a='FTP + SSL/TLS', b='Encrypted', say='FTPS, FTP plus encryption।'),
  dict(t='SFTP', a='SSH pe, port 22', b='*Sabse secure*, sealed tijori', say='SFTP, SSH पे, सब encrypted, sealed तिजोरी।'),
  dict(t='TFTP', a='UDP, no login', b='Sirf device boot ke liye', say='TFTP, छोटा, बिना login, सिर्फ़ routers और devices के लिए।'),
 ]),
]),
dict(title='Telnet', short='Telnet', q=['u5-q3'], slides=[
 dict(k='list', h='Telnet: door ke computer pe kaam', say='Telnet। भिलाई में बैठ के रायपुर के computer पे text से काम करना।', items=[
  dict(t='TCP port 23, client-server', say='TCP port तेईस, client server model।'),
  dict(t='NVT', d='Dono taraf common terminal format', say='NVT, Network Virtual Terminal, दोनों तरफ़ common format।'),
  dict(t='Uses', d='Remote login, routers configure, port test', say='Uses, remote login, router configure करना।'),
  dict(t='Problem: *password bhi plain text*', d='Isliye ab SSH (port 22)', say='पर problem, सब कुछ plain text में, password भी। इसलिए अब SSH use होता है।'),
 ]),
]),
dict(title='Search engine registration', short='SEO', q=['u5-q4'], slides=[
 dict(k='flow', h='Google = *badi library*', say='Search engine registration। Google एक बड़ी library है और robots उसके librarian।', items=[
  dict(t='Submit', d='Search Console + sitemap.xml', say='पहले librarian को बताओ, Search Console में sitemap submit।'),
  dict(t='Crawl', d='Robots page padhte', say='Robots pages पढ़ते हैं, crawling।'),
  dict(t='Index', d='Catalog me rakhna', say='Catalog में रखना, indexing।'),
  dict(t='Rank', d='Shelf me kitna aage', say='और ranking, shelf में कितना आगे। Content, keywords, backlinks, speed, mobile friendly।'),
 ]),
]),
dict(title='Usenet aur IRC', short='Usenet & IRC', q=['u5-q5'], slides=[
 dict(k='compare', h='Usenet vs IRC', cols=['Point', 'Usenet', 'IRC'], say='आख़िरी, Usenet और IRC।', items=[
  dict(t='Kya', a='Har jagah copy hone wala *notice board*', b='Live *group chat*', say='Usenet, हर department में copy होने वाला notice board। IRC, live group chat।'),
  dict(t='Timing', a='Asynchronous', b='Real-time', say='Usenet में अपने time पे पढ़ो, IRC real time।'),
  dict(t='Unit', a='Newsgroups: comp.*, sci.*', b='Channels: #sstc', say='Usenet में newsgroups, IRC में hash वाले channels।'),
  dict(t='Aaj', a='Reddit, forums', b='Discord, Slack', say='आज के Reddit और Discord इन्हीं के पोते हैं।'),
 ]),
 dict(k='punch', h='IWT *complete*! Ab exam ki website live karo.', sub='Har unit ke tables aur diagrams revise karo', say='IWT पूरा! अब दिमाग की website live करो। Tables और diagrams revise करना। All the best!'),
]),
])
