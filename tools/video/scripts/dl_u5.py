V = dict(key='dl-u5', title='Applications of deep learning', crumb='Semcrasher · Deep Learning · Unit 5', chapters=[
dict(asked=5, title='Video analytics', short='Video analytics', q=['u5-q1'], slides=[
 dict(k='title', tag='Unit 5 · Deep Learning', h='Deep learning ke *applications*', sub='Theory ho gayi, ab dekhte hain yeh sab asli duniya me kahan chalta hai', chips=['Video analytics', 'Image tasks', 'NLP', 'Tokenization', 'Speech'], i='rocket',
  say='Unit 5, last unit! अब तक theory पढ़ी, अब देखते हैं ये सब असली दुनिया में कहाँ चलता है। ये unit सबसे scoring है, तो ध्यान से।'),
 dict(k='example', h='Video analytics = *traffic camera jo khud challan kaate*', i='cctv', tag='Desi example', say='पहला, video analytics।', items=[
  dict(t='Raipur ke signal pe camera', say='रायपुर के traffic signal पे camera लगा है।'),
  dict(t='Khud dekhta hai: *signal toda? helmet nahi?*', say='वो खुद देख लेता है कि किसने signal तोड़ा, किसने helmet नहीं पहना।'),
  dict(t='Number plate padh ke *challan ghar pe*', say='Number plate पढ़ के challan घर भेज देता है। कोई इंसान चौबीस घंटे video नहीं देख रहा। यही video analytics है।'),
 ]),
 dict(k='flow', h='Video analytics *pipeline*', say='Pipeline, diagram ज़रूर बनाना।', items=[
  dict(t='Capture', d='Camera', say='Camera से video।'),
  dict(t='Frames', d='Video → images', say='Video को frames में तोड़ो।'),
  dict(t='Detection', d='CNN: kya hai', say='CNN हर frame में objects ढूंढता है।'),
  dict(t='Tracking', d='Frame to frame follow', say='Same object को frame to frame follow करो।'),
  dict(t='Activity', d='LSTM: kya ho raha hai', say='LSTM frames को time में जोड़ के समझता है क्या हो रहा है, भागना, गिरना, लड़ाई।'),
  dict(t='Alert', d='Turant alarm', say='कुछ गलत हो तो तुरंत alert। Applications: security, traffic, retail, sports।'),
 ]),
]),
dict(asked=5, title='Image classification, detection, segmentation', short='Image tasks', q=['u5-q2', 'u5-q8'], slides=[
 dict(k='compare', h='Ek photo: *gaay aur do kutte*', cols=['Task', 'Sawaal', 'Output'], say='अब image के तीन काम। एक photo सोचो जिसमें सड़क पे एक गाय और दो कुत्ते हैं।', items=[
  dict(t='Classification', a='Photo me *kya* hai?', b='Ek label: "dog"', say='Classification पूछता है, photo में क्या है। Answer, dog। पूरी photo का एक label।'),
  dict(t='Detection', a='*Kya aur kahan*?', b='Har object pe box + label', say='Detection पूछता है, क्या और कहाँ। हर कुत्ते और गाय के around box। Models, YOLO जो बहुत तेज़ है, और Faster R CNN।'),
  dict(t='Segmentation', a='*Har pixel* kiska?', b='Pixel-level rang', say='Segmentation पूछता है, हर pixel किसका। Semantic में सारे कुत्ते एक रंग, instance में कुत्ता एक और कुत्ता दो अलग। Medical में U Net famous है।'),
 ]),
 dict(k='list', h='Image processing ke *fundamental steps*', say='और DIP वाले fundamental steps, जो यहाँ भी पूछे जाते हैं।', items=[
  dict(t='Acquisition → enhancement → restoration', i='camera', say='Acquisition, enhancement, restoration।'),
  dict(t='Colour → wavelets → compression', i='palette', say='Colour processing, wavelets, compression।'),
  dict(t='Morphology → segmentation', i='shapes', say='Morphology, segmentation।'),
  dict(t='Representation → recognition', i='tag', say='Representation और recognition।'),
  dict(t='Beech me knowledge base', i='database', say='और बीच में knowledge base, जो सबको guide करता है।'),
 ]),
]),
dict(asked=5, title='NLP aur tokenization', short='NLP', q=['u5-q3', 'u5-q6'], slides=[
 dict(k='example', h='NLP = *insaan aur computer ka translator*', i='languages', tag='Desi example', say='अब NLP, Natural Language Processing।', items=[
  dict(t='"Kal Raipur me baarish hogi kya?"', say='तुम Google Assistant से पूछते हो, कल रायपुर में बारिश होगी क्या?'),
  dict(t='Computer sirf *numbers* samajhta hai', say='Computer सिर्फ़ numbers समझता है, हमारी भाषा नहीं।'),
  dict(t='NLP = beech ka *pul*', say='NLP बीच का पुल है। दो हिस्से, NLU यानी समझना, और NLG यानी बोलना।'),
 ]),
 dict(k='flow', h='NLP *pipeline* aur techniques', say='Techniques, pipeline के order में।', items=[
  dict(t='Tokenization', d='Sentence → tokens', say='Tokenization, sentence को tokens में तोड़ना।'),
  dict(t='Stop words hatao', d='is, the, a', say='Stop words हटाओ।'),
  dict(t='Stemming / lemmatization', d='playing → play, better → good', say='Stemming, playing से play। Lemmatization dictionary से, better से good।'),
  dict(t='POS + NER', d='Noun/verb, naam pehchaanna', say='POS tagging और NER, यानी नाम पहचानना। शुभम person, भिलाई place।'),
  dict(t='Representation', d='TF-IDF, embeddings', say='फिर words को numbers में, TF IDF या embeddings।'),
  dict(t='Model', d='LSTM, BERT, GPT', say='और model, LSTM या BERT, GPT।'),
 ]),
 dict(k='list', h='Tokenization ke *types* aur NLP *applications*', say='Tokenization के types, और N25 वाली तीन applications।', items=[
  dict(t='Word / sentence', d='"Mujhe chai pasand hai" → 4 tokens', i='text', say='Word और sentence tokenization।'),
  dict(t='Sub-word (BPE)', d='unhappiness → un + happiness', i='split', say='Sub word, unhappiness को un और happiness। नए words भी समझ आते हैं। BERT और GPT यही use करते हैं।'),
  dict(t='Application 1: translation', i='globe', say='Application एक, Google Translate।'),
  dict(t='Application 2: chatbots, assistants', i='bot', say='दो, chatbots और Alexa।'),
  dict(t='Application 3: sentiment analysis', i='smile', say='तीन, sentiment analysis, review अच्छा है या बुरा। बस sarcasm पकड़ना अभी भी मुश्किल है, जैसे वाह, क्या service है!'),
 ]),
]),
dict(asked=4, title='Speech recognition', short='Speech', q=['u5-q4', 'u5-q7'], slides=[
 dict(k='example', h='Kharab network wala *phone call*', i='phone', tag='Desi example', say='आख़िरी topic, speech recognition।', items=[
  dict(t='Dost ki aadhi awaaz aati hai', say='Network खराब है, दोस्त की आधी आवाज़ आती है।'),
  dict(t='Kaan: *kaunse sounds* = acoustic model', say='कान बताता है कौन से sounds सुने। ये acoustic model है।'),
  dict(t='Dimaag: *kaunsa sentence sense banata* = language model', say='दिमाग guess करता है, कल college पे मिलते हैं, क्योंकि यही sense बनाता है। ये language model है।'),
 ]),
 dict(k='flow', h='Speech recognition *pipeline*', say='Pipeline।', items=[
  dict(t='Audio', say='Audio।'),
  dict(t='Features', d='MFCC, spectrogram', say='Features, MFCC।'),
  dict(t='Acoustic model', d='Awaaz → sounds', say='Acoustic model, आवाज़ से sounds।'),
  dict(t='Language model', d='Sahi word sequence', say='Language model, सही words का sequence।'),
  dict(t='Decoder → text', say='Decoder दोनों मिला के text देता है।'),
 ]),
 dict(k='list', h='Supervised ya *unsupervised*?', say='और trick question: speech recognition supervised है या unsupervised?', items=[
  dict(t='Mainly supervised', d='Audio + transcript se seekhta hai', i='graduation-cap', say='मुख्य रूप से supervised, क्योंकि audio के साथ उसका लिखा transcript देते हैं।'),
  dict(t='Language model: self-supervised', d='Sirf text se', i='book-open', say='पर language model सिर्फ़ text से सीखता है, self supervised।'),
  dict(t='wav2vec 2.0', d='Pehle bina label, phir fine-tune', i='layers', say='और wav2vec जैसे modern models पहले बिना label वाली audio से सीखते हैं, फिर थोड़े labelled data से fine tune। यानी answer: mainly supervised, पर modern systems semi या self supervised।'),
 ]),
 dict(k='punch', h='Deep Learning *complete*! Ab exam hall ki baari.', sub='Har unit ke notes, Simple version aur PYQ app me hain', say='Deep Learning पूरा हुआ! अब exam hall की बारी। हर unit से part a ज़रूर करना, और दो long answers। All the best, फोड़ के आना!'),
]),
])
