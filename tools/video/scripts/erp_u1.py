V = dict(key='erp-u1', title='Introduction, evolution, benefits and SAP', crumb='Semcrasher · ERP · Unit 1', chapters=[
dict(title='ERP kya hai aur evolution', short='Evolution', q=['u1-q4', 'u1-q6'], slides=[
 dict(k='title', tag='Unit 1 · ERP', h='ERP: ek system, saare departments', sub='Sabse safe subject: pure theory, aur aadha paper repeat',
  say='ERP की Unit 1 में स्वागत है! ERP सबसे safe subject है, pure theory, कोई numerical नहीं, और हर paper का आधा हिस्सा पुराने papers से repeat। चलो marks पक्के करते हैं।'),
 dict(k='example', h='ERP = *ek register, saare departments*', tag='Desi example', say='पहले समझो ERP है क्या।', items=[
  dict(t='Car showroom: sales ka register alag, service ka alag, accounts ka alag', say='एक car showroom सोचो। Sales का register अलग, service का अलग, accounts का अलग।'),
  dict(t='Ek customer ki info *teen jagah*, teeno alag', say='एक customer की info तीन जगह, और तीनों में अलग अलग!'),
  dict(t='ERP: *ek database*, sab departments jude', say='ERP सब departments को एक database पे जोड़ देता है। Sale हुई तो stock और accounts तुरंत update।'),
 ]),
 dict(k='flow', h='ERP ka evolution', say='Evolution, timeline वाला सवाल। Mobile phone जैसा, पहले सिर्फ़ call, फिर सब कुछ।', items=[
  dict(t='1960s', d='Inventory control', say='साठ के दशक में, बस stock गिनना।'),
  dict(t='1970s: MRP', d='Material kab, kitna', say='सत्तर में MRP, कौन सा material कब और कितना।'),
  dict(t='1980s: MRP II', d='+ machine, labour, finance', say='अस्सी में MRP two, material के साथ machines, labour, finance भी।'),
  dict(t='1990s: ERP', d='Poori company, Gartner ne naam diya', say='नब्बे में ERP, पूरी company, नाम Gartner ने दिया।'),
  dict(t='2000s: ERP II', d='+ suppliers, customers, web', say='दो हज़ार के बाद ERP two, company के बाहर suppliers और customers भी।'),
  dict(t='Ab: Cloud ERP', d='AI, mobile', say='और अब cloud ERP, AI और mobile के साथ।'),
 ]),
 dict(k='compare', h='MRP vs MRP II, ERP vs ERP II', cols=['Pair', 'Pehla', 'Doosra'], say='Differences, N23 में पूछा था।', items=[
  dict(t='MRP vs MRP II', a='Sirf material', b='Material + machines + labour + finance', say='MRP सिर्फ़ माल, MRP two माल, machine और पैसा सब।'),
  dict(t='Loop', a='Open loop', b='Closed loop, what-if', say='MRP two closed loop है, plan को actual से check करता है।'),
  dict(t='ERP vs ERP II', a='Company ke andar', b='Andar + bahar, web-based', say='ERP company के अंदर, ERP two बाहर के partners भी, web पे।'),
 ]),
]),
dict(title='Direct aur indirect benefits', short='Benefits', q=['u1-q2'], slides=[
 dict(k='compare', h='Benefits: gin sakte vs mehsoos hote', cols=['#', 'Direct (tangible)', 'Indirect (intangible)'], say='Benefits, हर paper में। Direct वो जो पैसे में गिन सको, indirect वो जो महसूस हों।', items=[
  dict(t='1', a='Inventory kam', b='Better decisions', say='Direct, inventory कम। Indirect, decisions बेहतर।'),
  dict(t='2', a='Operating cost kam', b='Customer satisfaction', say='Operating cost कम, और customer खुश।'),
  dict(t='3', a='Fast month-end closing', b='Transparency', say='Accounts का closing दिनों में, और सबको एक data दिखता है।'),
  dict(t='4', a='On-time delivery', b='Standard processes, image', say='Delivery time पे, और company की image professional।'),
 ]),
]),
dict(title='Cross-functional integrated ERP', short='Cross-functional', q=['u1-q1'], slides=[
 dict(k='compare', h='Planning, design, implementation ke issues', cols=['Stage', 'Issues', 'Ek line'], say='Cross functional integrated ERP के issues। सब departments एक system पे, बड़ा फ़ायदा, पर तीनों stages में ध्यान।', items=[
  dict(t='Planning', a='Top management support, goals, budget, sahi package, big-bang ya phased', b='Upar se commitment', say='Planning में, top management का support, clear goals, budget, सही package।'),
  dict(t='Design', a='BPR, fit-gap analysis, kam customisation, master data', b='Process pehle theek', say='Design में, BPR, fit gap analysis, customisation कम।'),
  dict(t='Implementation', a='Change management, training, data migration, testing', b='Log saath ho', say='Implementation में, change management, training, data migration, testing।'),
 ]),
]),
dict(title='SAP', short='SAP', q=['u1-q3'], slides=[
 dict(k='list', h='SAP aur SAP R/3', say='SAP, पाँच में से चार papers। SAP ERP का Android है।', items=[
  dict(t='SAP = Systems, Applications and Products', d='German company, 1972', say='SAP यानी Systems, Applications and Products in data processing। German company।'),
  dict(t='R/3 = *Real-time, 3-tier*', d='Presentation, application, database', say='R three यानी real time और three tier, presentation, application, database।'),
  dict(t='Modules', d='FI, CO, SD, MM, PP, HR, QM, PM', say='Modules, FI, CO, SD, MM, PP, HR।'),
  dict(t='Benefits', d='Integration, real-time, best practices, scalable', say='Benefits, integration, real time data, best practices, scalable। BSP और Tata जैसी companies SAP use करती हैं।'),
 ]),
]),
dict(title='Fundamental technology', short='Technology', q=['u1-q5'], slides=[
 dict(k='list', h='ERP ki neev', say='आख़िरी, ERP की fundamental technology। ERP building है, ये उसकी नींव।', items=[
  dict(t='Client-server, 3-tier', say='Client server, three tier।'),
  dict(t='RDBMS + *single database*', d='Oracle, HANA', say='Relational database, और एक ही integrated database, ERP की जान।'),
  dict(t='GUI + network', d='LAN, WAN, VPN, internet', say='GUI और network।'),
  dict(t='4GL, CASE tools, web, cloud, mobile', say='4GL और CASE tools, web, cloud और mobile।'),
 ]),
 dict(k='punch', h='Unit 1 *done*. Ek system, saare marks.', sub='Tables aur timeline notes me revise karo', say='Unit 1 ख़त्म! एक system, सारे marks। Timeline और tables एक बार revise करना। All the best!'),
]),
])
