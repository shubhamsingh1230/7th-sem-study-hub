V = {
 "key": "iwt-u3",
 "title": "XML",
 "crumb": "Semcrasher · IWT · Unit 3",
 "chapters": [
  {
   "asked": 5,
   "title": "DTD: attributes aur entities",
   "short": "DTD",
   "q": [
    "u3-q1",
    "u3-q6",
    "u3-q7"
   ],
   "slides": [
    {
     "k": "title",
     "tag": "Unit 3 · IWT",
     "h": "XML ki duniya",
     "sub": "Apne tags, apne rules, aur ek strict rule book",
     "say": "IWT की Unit 3, XML। XML में tags तुम खुद बनाते हो, पर rules बहुत strict हैं। एक गलती, और पूरी file error। चलो समझते हैं।"
    },
    {
     "k": "example",
     "h": "DTD = *XML ki rule book*",
     "tag": "Desi example",
     "say": "सबसे पक्का topic, DTD। पाँच में से पाँच papers।",
     "items": [
      {
       "t": "University ka answer sheet format: roll no. upar, phir answers",
       "say": "University की answer sheet का format सोचो, roll number ऊपर, फिर answers, फिर signature।"
      },
      {
       "t": "Format follow nahi kiya = *copy reject*",
       "say": "Format follow नहीं किया तो copy reject।"
      },
      {
       "t": "DTD bhi batata hai: kaunse tags, kis order me, kaunse attributes",
       "say": "DTD भी XML के लिए यही बताता है, कौन से tags, किस order में, कौन से attributes ज़रूरी।"
      }
     ]
    },
    {
     "k": "list",
     "h": "DTD ke components",
     "say": "Components।",
     "items": [
      {
       "t": "<!ELEMENT>",
       "d": "Tags aur unke bachche: student (name, roll)",
       "say": "ELEMENT, कौन से tags और उनके अंदर क्या।"
      },
      {
       "t": "<!ATTLIST>",
       "d": "Attributes: CDATA, ID; #REQUIRED, #IMPLIED, #FIXED",
       "say": "ATTLIST, attributes। Type जैसे CDATA या ID, और default जैसे REQUIRED, IMPLIED, FIXED।"
      },
      {
       "t": "<!ENTITY>",
       "d": "Shortcut: &college; = SSTC Bhilai",
       "say": "ENTITY, shortcut। एक बार college बराबर SSTC भिलाई लिखो, फिर हर जगह ampersand college।"
      },
      {
       "t": "? * +",
       "d": "0-1, 0 ya zyada, 1 ya zyada",
       "say": "और occurrence symbols, question mark ज़ीरो या एक, star ज़ीरो या ज़्यादा, plus एक या ज़्यादा।"
      }
     ]
    },
    {
     "k": "compare",
     "h": "Internal vs external DTD",
     "cols": [
      "Point",
      "Internal",
      "External"
     ],
     "say": "Internal और external DTD।",
     "items": [
      {
       "t": "Kahan",
       "a": "XML ke andar DOCTYPE [ ]",
       "b": "Alag .dtd file, SYSTEM se",
       "say": "Internal XML के अंदर, external अलग dtd file में।"
      },
      {
       "t": "Fayda",
       "a": "Ek file me sab",
       "b": "Kai XML files *share* karein",
       "say": "External का फ़ायदा, कई XML files एक ही DTD share करें।"
      }
     ]
    }
   ]
  },
  {
   "asked": 4,
   "title": "XML vs HTML",
   "short": "XML vs HTML",
   "q": [
    "u3-q2"
   ],
   "slides": [
    {
     "k": "compare",
     "h": "HTML = display window, XML = godown register",
     "cols": [
      "Point",
      "HTML",
      "XML"
     ],
     "say": "XML और HTML का फ़र्क। HTML दुकान की display window है, XML godown का register।",
     "items": [
      {
       "t": "Kaam",
       "a": "Data *dikhana*",
       "b": "Data *store aur transport*",
       "say": "HTML data दिखाता है, XML data store और transport करता है।"
      },
      {
       "t": "Tags",
       "a": "Pehle se fixed",
       "b": "Apne khud banao",
       "say": "HTML के tags fixed, XML में अपने tags।"
      },
      {
       "t": "Galti",
       "a": "Chala leta hai",
       "b": "Ek galti = error",
       "say": "HTML गलती चला लेता है, XML में एक गलती और error।"
      },
      {
       "t": "Case",
       "a": "Insensitive",
       "b": "Sensitive",
       "say": "XML case sensitive है, Name और name अलग।"
      },
      {
       "t": "Example",
       "a": "<p>Riya 85</p>",
       "b": "<marks>85</marks>",
       "say": "HTML में बस Riya पचासी दिखता है, XML में computer समझता है कि पचासी marks हैं।"
      }
     ]
    },
    {
     "k": "exam",
     "h": "Exam me aise likho",
     "say": "Exam में ये answer ऐसे लिखो।",
     "items": [
      {
       "t": "Dono ki definition",
       "say": "दोनों की definition।"
      },
      {
       "t": "Same data dono me likh ke dikhao",
       "say": "Same data दोनों में लिख के दिखाओ।"
      },
      {
       "t": "10 row ka table",
       "say": "दस row का table।"
      }
     ]
    }
   ]
  },
  {
   "asked": 4,
   "title": "XML file aur well-formed rules",
   "short": "XML file",
   "q": [
    "u3-q3"
   ],
   "slides": [
    {
     "k": "list",
     "h": "XML document ke parts",
     "say": "XML file के parts, और N25 वाली student record file।",
     "items": [
      {
       "t": "Prolog",
       "d": "<?xml version=\"1.0\"?>",
       "say": "Prolog, XML declaration।"
      },
      {
       "t": "Root element",
       "d": "Sirf ek: <college>",
       "say": "Root element, सिर्फ़ एक।"
      },
      {
       "t": "Child elements + attributes",
       "d": "<student roll=\"101\">",
       "say": "अंदर child elements और attributes।"
      },
      {
       "t": "Text data",
       "d": "<name>Riya</name>",
       "say": "और text data।"
      }
     ]
    },
    {
     "k": "exam",
     "h": "Well-formed rules",
     "say": "Well formed rules, ये पक्के याद रखो।",
     "items": [
      {
       "t": "Ek hi root element",
       "say": "एक ही root element।"
      },
      {
       "t": "Har tag band karo",
       "say": "हर tag बंद करो।"
      },
      {
       "t": "Sahi nesting: jo baad me khula, woh pehle band",
       "say": "सही nesting, जो बाद में खुला वो पहले बंद।"
      },
      {
       "t": "Attribute values quotes me, case same",
       "say": "Attribute values quotes में, और case same। Valid का मतलब, well formed plus DTD या schema follow।"
      }
     ]
    }
   ]
  },
  {
   "asked": 3,
   "title": "Namespaces aur XML Schema",
   "short": "NS & XSD",
   "q": [
    "u3-q4",
    "u3-q5"
   ],
   "slides": [
    {
     "k": "example",
     "h": "Namespace = *tag ka surname*",
     "tag": "Desi example",
     "say": "Namespaces।",
     "items": [
      {
       "t": "Class me do *Rahul*: teacher bole toh dono khade",
       "say": "Class में दो राहुल हैं, teacher राहुल बोले तो दोनों खड़े।"
      },
      {
       "t": "Rahul Sharma, Rahul Verma: *confusion khatam*",
       "say": "Surname लगा दो, confusion ख़त्म।"
      },
      {
       "t": "f:table aur h:table, xmlns:f=\"URI\"",
       "say": "XML में भी furniture वाला table और HTML वाला table, prefix लगा दो, f colon table और h colon table, हर prefix एक unique URI से जुड़ा।"
      }
     ]
    },
    {
     "k": "compare",
     "h": "DTD vs XML Schema (N25)",
     "cols": [
      "Point",
      "DTD",
      "XSD"
     ],
     "say": "और XML Schema, DTD का smart भाई। N25 में यही comparison पूछा।",
     "items": [
      {
       "t": "Syntax",
       "a": "Alag syntax",
       "b": "Khud XML me",
       "say": "DTD का अलग syntax, XSD खुद XML में लिखा।"
      },
      {
       "t": "Data types",
       "a": "Nahi, sab text",
       "b": "string, integer, date",
       "say": "DTD data type नहीं जानता, XSD जानता है, marks integer होने चाहिए।"
      },
      {
       "t": "Restrictions",
       "a": "Nahi",
       "b": "Haan: marks 0 se 100",
       "say": "XSD में limits भी, marks ज़ीरो से सौ।"
      },
      {
       "t": "Namespaces",
       "a": "Nahi",
       "b": "Haan",
       "say": "और namespaces support।"
      }
     ]
    },
    {
     "k": "exam",
     "h": "Exam me aise likho",
     "say": "Exam में ये answer ऐसे लिखो।",
     "items": [
      {
       "t": "Namespace: problem + solution example",
       "say": "Namespace में problem और solution दोनों का example।"
      },
      {
       "t": "XSD: simple vs complex type + example",
       "say": "XSD में simple और complex type, और एक example।"
      },
      {
       "t": "DTD vs XSD table",
       "say": "और DTD vs XSD का table।"
      }
     ]
    }
   ]
  },
  {
   "asked": 2,
   "title": "XML DOM aur parsers",
   "short": "XML DOM",
   "q": [
    "u3-q8"
   ],
   "slides": [
    {
     "k": "compare",
     "h": "DOM vs SAX parser",
     "cols": [
      "Point",
      "DOM",
      "SAX"
     ],
     "say": "आख़िरी, N25 वाला XML DOM। DOM पूरी XML file को memory में tree बना देता है। Parser दो तरह के।",
     "items": [
      {
       "t": "Kaise",
       "a": "Poori file ka tree memory me",
       "b": "Line by line, events",
       "say": "DOM पूरी किताब खुली रखता है। SAX एक page पढ़ो, पलटो, वापस नहीं।"
      },
      {
       "t": "Memory",
       "a": "Zyada",
       "b": "Kam",
       "say": "DOM memory ज़्यादा लेता है, SAX कम।"
      },
      {
       "t": "Edit",
       "a": "Haan: add, change, delete",
       "b": "Sirf padhna",
       "say": "DOM से edit कर सकते हो, SAX सिर्फ़ पढ़ता है।"
      },
      {
       "t": "Kab",
       "a": "Chhoti file, editing",
       "b": "Badi file, fast reading",
       "say": "छोटी file और editing के लिए DOM, बहुत बड़ी file के लिए SAX।"
      }
     ]
    },
    {
     "k": "punch",
     "h": "Unit 3 *done*. Rules follow karo, valid raho.",
     "sub": "XML + DTD ka ek example khud likh ke dekho",
     "say": "Unit 3 ख़त्म! XML की तरह exam में भी rules follow करो, valid रहो। एक XML plus DTD example खुद लिख के देखना। All the best!"
    }
   ]
  }
 ]
}
