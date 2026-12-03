V = dict(key='dl-u4', title='CNN and RNN', crumb='Semcrasher · Deep Learning · Unit 4', chapters=[
dict(asked=5, title='CNN architecture', short='CNN', q=['u4-q1'], slides=[
 dict(k='title', tag='Unit 4 · Deep Learning', h='CNN aur *RNN*', sub='Images dekhne wala dimaag aur yaad rakhne wala dimaag', chips=['CNN', 'Famous CNNs', 'RNN', 'Vanishing gradient', 'LSTM / GRU'], i='scan-eye',
  say='Unit 4 में स्वागत है! आज दो दिमाग समझेंगे। एक जो images देखता है, CNN, और एक जो बातें याद रखता है, RNN। CNN architecture पाँच में से पाँच papers में आया है, तो ये पक्का है।'),
 dict(k='example', h='CNN = *station pe dost dhoondhna*', i='train-front', tag='Desi example', say='पहले CNN।', items=[
  dict(t='Bhilai Nagar station, bheed bahut hai', say='सोचो तुम भिलाई नगर station पे भीड़ में अपने दोस्त को ढूंढ रहे हो।'),
  dict(t='Aankh poori bheed nahi, *chhote hisse* scan karti hai', say='तुम्हारी आँख पूरी भीड़ एक साथ नहीं देखती, छोटे छोटे हिस्से scan करती है।'),
  dict(t='Pehle *edges*, phir aankh-naak, phir *poora chehra*', say='पहले edges, फिर आँख और नाक, फिर पूरा चेहरा। CNN भी image ऐसे ही देखता है। पहली layers edges, बीच की shapes, आख़िरी पूरी चीज़।'),
 ]),
 dict(k='flow', h='CNN ki *layers*', say='अब layers, left से right। Diagram में हर box के नीचे size लिखना।', items=[
  dict(t='Input', d='Image: height × width × 3', say='Input, image, height गुणा width गुणा तीन channels।'),
  dict(t='Convolution', d='Chhote filters slide karte hain', say='Convolution layer, छोटे filters जैसे तीन बाय तीन image पे slide करते हैं और feature maps बनाते हैं। हर filter एक pattern ढूंढता है।'),
  dict(t='ReLU', d='Negative = 0', say='ReLU, negative values को ज़ीरो कर देता है।'),
  dict(t='Pooling', d='Size chhota, strong features', say='Pooling, feature map छोटा करता है। Max pooling हर window का सबसे बड़ा number रखता है।'),
  dict(t='Fully connected', d='Flatten + decision', say='फिर flatten करके fully connected layers decision लेती हैं।'),
  dict(t='Softmax', d='Class ki probability', say='और softmax हर class की probability देता है।'),
 ]),
 dict(k='list', h='Pooling *kyun*? (N25 me alag se)', say='Pooling क्यों use होता है? N25 में यही अलग से पूछा।', items=[
  dict(t='Size aur computation kam', i='minimize-2', say='Size छोटा, तो computation और memory कम।'),
  dict(t='Parameters kam = overfitting kam', i='shield', say='Parameters कम, तो overfitting कम।'),
  dict(t='Translation invariance', d='Cheez thodi khiske toh bhi pehchaan', i='move', say='Translation invariance, चीज़ थोड़ी खिसक जाए तो भी पहचान ले।'),
  dict(t='Strong features rakhta hai', i='star', say='और सबसे strong features रखता है, कमज़ोर details हटाता है।'),
 ]),
]),
dict(asked=4, title='Famous CNNs', short='Famous CNNs', q=['u4-q2', 'u4-q7'], slides=[
 dict(k='compare', h='Phones ki history jaisa: *famous CNNs*', cols=['Network', 'Saal', 'Naya kya laaya'], say='अब famous CNNs। इसे mobile phones की history समझो।', items=[
  dict(t='LeNet-5', a='1998, Yann LeCun', b='CNN ka *blueprint*: conv, pool, shared weights', say='LeNet पाँच, 1998, Yann LeCun। Cheque पे लिखे digits पहचानता था। CNN का basic blueprint यहीं से। Keypad phone।'),
  dict(t='AlexNet', a='2012', b='*ReLU*, dropout, 2 GPUs, data augmentation', say='AlexNet, 2012। ImageNet competition जीता और deep learning की लहर शुरू। ReLU से training लगभग छह गुना तेज़, dropout, data augmentation, और दो GPUs। पहला बड़ा smartphone।'),
  dict(t='ZF-Net', a='2013', b='Chhote filters 7×7, *visualization*', say='ZF Net, 2013। AlexNet का सुधरा version। पहली layer के filters ग्यारह से सात, और deconvnet से दिखाया कि हर layer क्या देखती है।'),
  dict(t='VGGNet', a='2014, Oxford', b='Sirf *3×3* filters, 16–19 layers', say='VGG, 2014, Oxford। सिर्फ़ तीन बाय तीन filters, सोलह से उन्नीस layers। साबित किया कि गहराई ज़रूरी है। बस भारी बहुत है।'),
  dict(t='GoogLeNet', a='2014', b='Inception module, kam parameters', say='GoogLeNet, inception module, एक ही layer में अलग size के filters, कम parameters।'),
 ]),
]),
dict(asked=3, title='RNN aur BPTT', short='RNN & BPTT', q=['u4-q3', 'u4-q4'], slides=[
 dict(k='example', h='RNN = *web series wala dost*', i='tv', tag='Desi example', say='अब RNN।', items=[
  dict(t='Feedforward dost: har episode *bhool ke* dekhta hai', say='एक दोस्त हर episode भूल के देखता है, कहानी समझ ही नहीं आती। ये feedforward network है।'),
  dict(t='RNN dost: har episode ke baad *summary yaad* rakhta hai', say='दूसरा दोस्त हर episode के बाद एक छोटा summary याद रखता है और अगले episode में use करता है। ये RNN है, इसके पास memory है।'),
 ]),
 dict(k='list', h='RNN ke *key points*', say='Key points।', items=[
  dict(t='Loop + hidden state', d='Current input + pichhla hidden state', i='repeat', say='हर time step पे current input के साथ पिछला hidden state भी लेता है।'),
  dict(t='Same weights har step pe', d='Weight sharing', i='copy', say='हर step पे same weights, weight sharing।'),
  dict(t='Koi bhi length', d='Sentence, audio, stock price', i='ruler', say='कोई भी length का sequence, sentence, audio, stock price।'),
  dict(t='Diagram', d='Folded (loop) + unrolled (t−1, t, t+1)', i='git-branch', say='Diagram दो: folded, loop वाला, और unrolled, तीन boxes line में।'),
  dict(t='BPTT', d='Unroll karke time me peeche backprop', i='undo-2', say='Training BPTT से, यानी unroll करके time में पीछे backprop। Truncated BPTT हर बीस steps का ही analysis करता है, जैसे coach हर दस over पे review करे। तेज़, कम memory।'),
 ]),
]),
dict(asked=3, title='Vanishing aur exploding gradients', short='Vanishing grad', q=['u4-q5'], slides=[
 dict(k='example', h='*Chinese whispers* khela hai?', i='ear', tag='Desi example', say='Vanishing और exploding gradients, N25 में exploding अलग से पूछा था।', items=[
  dict(t='20 log line me, kaan me baat aage', say='बीस लोग line में, पहला कान में बात बोलता है और आख़िरी तक पहुँचते पहुँचते...'),
  dict(t='Ya toh baat *gayab* = vanishing', say='या तो बात गायब हो जाती है। ये vanishing gradient है।'),
  dict(t='Ya *badh-chadh ke* kuch aur = exploding', say='या बढ़ चढ़ के कुछ और बन जाती है। ये exploding। Gradient भी layer by layer multiply होते हुए यही करता है।'),
 ]),
 dict(k='compare', h='Vanishing vs *exploding*', cols=['Point', 'Vanishing', 'Exploding'], say='Table।', items=[
  dict(t='Kya hota', a='Gradient lagbhag 0', b='Gradient bahut bada', say='Vanishing में gradient लगभग ज़ीरो, exploding में बहुत बड़ा।'),
  dict(t='Asar', a='Shuru ki layers seekhna band', b='Training unstable, NaN', say='Vanishing में शुरू की layers सीखना बंद कर देती हैं। Exploding में training unstable, loss NaN।'),
  dict(t='Kyun', a='Sigmoid / tanh, deep network', b='Bade weights, lambe sequence', say='Vanishing sigmoid और tanh से, exploding बड़े weights और लंबे sequences से।'),
  dict(t='Ilaaj', a='ReLU, LSTM/GRU, batch norm, ResNet', b='*Gradient clipping*, L2, chhota learning rate', say='इलाज: vanishing के लिए ReLU, LSTM, batch norm, ResNet के shortcut। Exploding के लिए gradient clipping, यानी limit से बड़ा हो तो काट दो।'),
 ]),
]),
dict(asked=3, title='LSTM aur GRU', short='LSTM vs GRU', q=['u4-q6', 'u4-q8'], slides=[
 dict(k='example', h='LSTM = *diary wala dost*', i='notebook-pen', tag='Desi example', say='आख़िरी और सबसे important, LSTM और GRU। N25 में LSTM architecture भी अलग से आया।', items=[
  dict(t='Diary = *cell state*, lambi memory', say='LSTM के पास एक diary है, cell state, लंबी memory।'),
  dict(t='Forget gate: *purani faltu baat kaato*', say='Forget gate, पुरानी फ़ालतू बात काटो।'),
  dict(t='Input gate: *nayi zaroori baat likho*', say='Input gate, नई ज़रूरी बात लिखो।'),
  dict(t='Output gate: *abhi kya batana hai*', say='Output gate, अभी क्या बताना है। तीन gates, एक diary।'),
 ]),
 dict(k='compare', h='LSTM vs *GRU*', cols=['Point', 'LSTM', 'GRU'], say='GRU बिना diary वाला smart दोस्त है, दो gates से काम चला लेता है।', items=[
  dict(t='Gates', a='3: forget, input, output', b='2: update, reset', say='LSTM में तीन gates, GRU में दो, update और reset।'),
  dict(t='Memory', a='Alag cell state', b='Sirf hidden state', say='LSTM में अलग cell state, GRU में सिर्फ़ hidden state।'),
  dict(t='Speed', a='Slow, zyada parameters', b='Tez, kam parameters', say='GRU तेज़ और हल्का।'),
  dict(t='Kab', a='Bahut lambe sequence, zyada data', b='Kam data, jaldi result', say='बहुत लंबे sequence हों तो LSTM, कम data हो तो GRU।'),
  dict(t='Same', a='Vanishing gradient solve, addition se memory', b='Same', say='और similarity: दोनों memory को ज़्यादातर addition से update करते हैं, इसलिए vanishing gradient solve होता है।'),
 ]),
 dict(k='punch', h='Unit 4 *done*. CNN dekhta hai, LSTM yaad rakhta hai.', sub='Aur tum? Dono karo: notes dekho aur yaad rakho.', say='Unit 4 ख़त्म! CNN देखता है, LSTM याद रखता है। और तुम? दोनों करो। Notes देखो और याद रखो। All the best!'),
]),
])
