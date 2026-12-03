V = {
 "key": "iwt-u4",
 "title": "Internet security and e-commerce",
 "crumb": "Semcrasher · IWT · Unit 4",
 "chapters": [
  {
   "asked": 6,
   "title": "EDI aur e-payments",
   "short": "EDI & payments",
   "q": [
    "u4-q1",
    "u4-q7"
   ],
   "slides": [
    {
     "k": "title",
     "tag": "Unit 4 · IWT",
     "h": "Security aur e-commerce",
     "sub": "Paisa online, chor bhi online. Bachke kaise rehna hai?",
     "say": "Unit 4 में स्वागत है। आज online पैसा और online चोर, दोनों की बात। ये unit हर paper में same topics पूछती है, तो ये free marks हैं।"
    },
    {
     "k": "example",
     "h": "EDI = *computer se computer kagaz*",
     "tag": "Desi example",
     "say": "पहला, EDI, Electronic Data Interchange।",
     "items": [
      {
       "t": "Pehle: order print, courier, wahan *dobara type*",
       "say": "पहले companies order print करती थीं, courier करती थीं, और वहाँ कोई दोबारा type करता था।"
      },
      {
       "t": "EDI: BSP ka system supplier ke system ko *seedha* order bheje",
       "say": "EDI में BSP का system supplier के system को सीधा purchase order भेज देता है, standard format में।"
      },
      {
       "t": "Standards: ANSI X12, EDIFACT",
       "say": "Standards, ANSI X12 और EDIFACT। फ़ायदे, कागज़ कम, गलती कम, speed ज़्यादा।"
      }
     ]
    },
    {
     "k": "flow",
     "h": "EDI kaise kaam karta hai",
     "say": "EDI का flow।",
     "items": [
      {
       "t": "Company A system"
      },
      {
       "t": "EDI translator",
       "d": "Standard format"
      },
      {
       "t": "VAN / internet"
      },
      {
       "t": "Partner ka translator"
      },
      {
       "t": "Company B system"
      }
     ]
    },
    {
     "k": "list",
     "h": "E-payment ke types",
     "say": "अब electronic payment के types।",
     "items": [
      {
       "t": "Cards",
       "d": "Credit / debit + OTP",
       "say": "Credit और debit cards।"
      },
      {
       "t": "Net banking",
       "d": "NEFT, RTGS, IMPS",
       "say": "Net banking, NEFT, RTGS, IMPS।"
      },
      {
       "t": "UPI",
       "d": "Chai wale bhaiya bhi lete hain",
       "say": "UPI, अब तो चाय वाले भैया भी QR रखते हैं।"
      },
      {
       "t": "E-wallet, e-cash, smart card, e-cheque",
       "say": "E wallets, e cash, smart cards, और e cheques।"
      }
     ]
    },
    {
     "k": "exam",
     "h": "Exam me aise likho",
     "say": "Exam में ये answer ऐसे लिखो।",
     "items": [
      {
       "t": "EDI definition + flow diagram + standards",
       "say": "EDI definition, flow diagram और standards।"
      },
      {
       "t": "Payment ke 7 types",
       "say": "Payment के सात types।"
      },
      {
       "t": "Security: SSL, OTP, 2FA, tokenization",
       "say": "और security, SSL, OTP, two factor।"
      }
     ]
    }
   ]
  },
  {
   "asked": 6,
   "title": "Virus aur uske types",
   "short": "Viruses",
   "q": [
    "u4-q2"
   ],
   "slides": [
    {
     "k": "example",
     "h": "Virus = *flu*",
     "tag": "Desi example",
     "say": "Virus, पाँच बार आया।",
     "items": [
      {
       "t": "Akela kuch nahi kar sakta, *file se chipakta* hai",
       "say": "Computer virus flu जैसा है। अकेला कुछ नहीं कर सकता, किसी file से चिपकता है।"
      },
      {
       "t": "File chali = virus jaaga, *phail gaya*",
       "say": "File चली तो virus जागा, और pen drive के साथ दूसरे laptop में फैल गया।"
      }
     ]
    },
    {
     "k": "flow",
     "h": "Virus ki life cycle",
     "say": "Life cycle।",
     "items": [
      {
       "t": "Dormant",
       "d": "Soya hua",
       "say": "Dormant, सोया हुआ।"
      },
      {
       "t": "Propagation",
       "d": "Copies banata",
       "say": "Propagation, copies बनाता है।"
      },
      {
       "t": "Triggering",
       "d": "Kisi event pe jaagta",
       "say": "Triggering, किसी event पे जागता है।"
      },
      {
       "t": "Execution",
       "d": "Asli nuksaan",
       "say": "Execution, असली नुकसान।"
      }
     ]
    },
    {
     "k": "list",
     "h": "Types of viruses",
     "say": "Types।",
     "items": [
      {
       "t": "Boot sector",
       "d": "Start hote hi",
       "say": "Boot sector virus, computer start होते ही।"
      },
      {
       "t": "File infector, macro",
       "d": ".exe aur Word macros",
       "say": "File infector और macro virus।"
      },
      {
       "t": "Polymorphic",
       "d": "Har baar code badle",
       "say": "Polymorphic, हर बार अपना रूप बदले, antivirus को चकमा।"
      },
      {
       "t": "Stealth, resident",
       "d": "Chhupe, RAM me baithe",
       "say": "Stealth छुपता है, resident RAM में बैठ जाता है। बचाव, antivirus, updates, backup, और अनजान attachment मत खोलो।"
      }
     ]
    }
   ]
  },
  {
   "asked": 6,
   "title": "Firewall",
   "short": "Firewall",
   "q": [
    "u4-q3"
   ],
   "slides": [
    {
     "k": "example",
     "h": "Firewall = *society gate ka guard*",
     "tag": "Desi example",
     "say": "Firewall।",
     "items": [
      {
       "t": "Har aane wale se: *kaun ho, kahan jaana*?",
       "say": "Society के gate पे guard हर आने वाले से पूछता है, कौन हो, कहाँ जाना है।"
      },
      {
       "t": "List me naam = andar, warna *bahar*",
       "say": "List में नाम है तो अंदर, वरना बाहर।"
      },
      {
       "t": "Firewall har *packet* ko rules se check karta hai",
       "say": "Firewall हर packet की source IP, destination IP, port और protocol rules से check करता है।"
      }
     ]
    },
    {
     "k": "list",
     "h": "Firewall ke types",
     "say": "Types, N25 में categories पूछी थीं।",
     "items": [
      {
       "t": "Packet filtering",
       "d": "IP packet screening, tez, sasta",
       "say": "Packet filtering, सिर्फ़ header देखता है।"
      },
      {
       "t": "Stateful inspection",
       "d": "Connection ka record",
       "say": "Stateful, connection का record रखता है।"
      },
      {
       "t": "Proxy / application gateway",
       "d": "Beech ka middleman, sabse secure",
       "say": "Proxy या application gateway, बीच का middleman, content भी check करता है।"
      },
      {
       "t": "Next-generation",
       "d": "Deep inspection, IPS",
       "say": "और next generation firewall।"
      }
     ]
    },
    {
     "k": "exam",
     "h": "Exam me aise likho",
     "say": "Exam में ये answer ऐसे लिखो।",
     "items": [
      {
       "t": "Definition + diagram (internet, firewall, network)",
       "say": "Definition और diagram।"
      },
      {
       "t": "Working steps",
       "say": "Working के steps।"
      },
      {
       "t": "Types + limitations",
       "say": "Types और limitations, अंदर के attack नहीं रोकता।"
      }
     ]
    }
   ]
  },
  {
   "asked": 4,
   "title": "Security threats",
   "short": "Threats",
   "q": [
    "u4-q4",
    "u4-q8"
   ],
   "slides": [
    {
     "k": "compare",
     "h": "Khatra teen jagah",
     "cols": [
      "Jagah",
      "Threats",
      "Bachaav"
     ],
     "say": "Client server security threats। Online order सोचो, चोर तीन जगह घात लगा सकता है।",
     "items": [
      {
       "t": "Client (tumhara phone)",
       "a": "Virus, Trojan, malicious mobile code, fake apps",
       "b": "Antivirus, sandbox, code signing",
       "say": "तुम्हारे phone में, virus, Trojan, fake apps।"
      },
      {
       "t": "Channel (raasta)",
       "a": "Eavesdropping, tampering, man-in-the-middle",
       "b": "Encryption, HTTPS",
       "say": "बीच के रास्ते में, data पढ़ लेना या बदल देना, public WiFi पे खासकर।"
      },
      {
       "t": "Server",
       "a": "Hacking, SQL injection, DDoS",
       "b": "Firewall, patching, input validation",
       "say": "और server पे, SQL injection और DDoS, जैसे result वाले दिन college की site बैठ जाती है।"
      }
     ]
    }
   ]
  },
  {
   "asked": 2,
   "title": "AAA",
   "short": "AAA",
   "q": [
    "u4-q5"
   ],
   "slides": [
    {
     "k": "example",
     "h": "AAA = *college library*",
     "tag": "Desi example",
     "say": "आख़िरी, AAA।",
     "items": [
      {
       "t": "ID card dikhao = *Authentication* (kaun ho)",
       "say": "Library के gate पे ID card दिखाओ, ये authentication है, तुम कौन हो।"
      },
      {
       "t": "3 kitaab ka rule = *Authorization* (kya kar sakte)",
       "say": "Students तीन किताब ले सकते हैं, teachers दस, ये authorization है।"
      },
      {
       "t": "Register me entry = *Accounting* (kya kiya)",
       "say": "Register में entry, किसने क्या कब लिया, ये accounting है। Protocols, RADIUS, TACACS plus, Kerberos।"
      }
     ]
    },
    {
     "k": "punch",
     "h": "Unit 4 *done*. OTP kisi ko mat batana!",
     "sub": "Yeh unit har paper me same topics poochti hai",
     "say": "Unit 4 ख़त्म! और हाँ, OTP किसी को मत बताना, चाहे वो खुद को bank manager बोले। All the best!"
    }
   ]
  }
 ]
}
