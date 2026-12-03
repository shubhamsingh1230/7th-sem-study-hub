V = dict(key='dl-u1', title='Neurons, MLP and feed-forward networks', crumb='Semcrasher · Deep Learning · Unit 1', chapters=[
dict(asked=0, title='Deep learning kya hai', short='DL vs ML', q=[], slides=[
 dict(k='title', tag='Unit 1 · Deep Learning', h='Neurons, *MLP* aur feed-forward networks', sub='5 topics jo har paper me aate hain, ek ek karke, bilkul aasaan bhasha me', chips=['MP neuron', 'Sigmoid', 'Feed-forward', 'MLP', 'Backprop'], i='brain',
  say='नमस्ते दोस्तों! Deep Learning की Unit 1 में आपका स्वागत है। आज के पाँच topics हर paper में आते हैं, तो चाय रख लो, phone silent कर दो, और चलो शुरू करते हैं।'),
 dict(k='list', h='AI, ML aur *Deep Learning*', say='सबसे पहले, AI, Machine Learning और Deep Learning में फ़र्क क्या है? ये part a में चार marks का पक्का सवाल है।', items=[
  dict(t='AI', d='Machine ko smart banana, koi bhi tareeka', i='cpu', say='AI सबसे बड़ा डिब्बा है। मतलब कोई भी तरीका जिससे machine इंसान जैसा smart काम करे।'),
  dict(t='Machine Learning', d='Data se khud seekhna, features insaan deta hai', i='database', say='Machine Learning AI के अंदर है। Machine data से सीखती है, लेकिन features यानी क्या देखना है, वो इंसान बताता है।'),
  dict(t='Deep Learning', d='Kai layers wale neural networks, features khud seekhta hai', i='layers', say='और Deep Learning, Machine Learning के अंदर है। इसमें कई layers वाले neural networks होते हैं जो features भी खुद सीख लेते हैं। Photo दो, edges, shapes, चेहरा, सब खुद पहचान लेगा।'),
  dict(t='Kab kya', d='Kam data: ML. Bahut data + images, audio: DL', i='scale', say='पर हर जगह Deep Learning ज़रूरी नहीं। Data कम है तो simple ML ही काफ़ी है। Deep Learning को बहुत data और GPU चाहिए, ये महँगा शौक है।'),
 ]),
]),
dict(asked=4, title='McCulloch-Pitts aur sigmoid neuron', short='MP & sigmoid', q=['u1-q1', 'u1-q5'], slides=[
 dict(k='example', h='McCulloch-Pitts neuron, *1943*', i='users', tag='Desi example', say='अब चलते हैं पहले computational neuron पे, McCulloch-Pitts neuron, साल 1943।', items=[
  dict(t='Hostel ke 3 dost: raat ko *Supela chaat* chalein?', say='मान लो hostel में तीन दोस्त हैं और plan बन रहा है कि रात को सुपेला चाट खाने चलें।'),
  dict(t='Har dost: *haan = 1*, *nahi = 0*', say='हर दोस्त या तो हाँ बोलेगा, यानी एक, या ना बोलेगा, यानी ज़ीरो।'),
  dict(t='Rule: kam se kam *2 haan* toh jaayenge (threshold θ = 2)', say='Rule ये है कि कम से कम दो हाँ आए, तभी जाएँगे। ये दो है हमारा threshold, theta।'),
  dict(t='Bas yahi MP neuron hai: *jodo aur faisla karo*', say='बस, यही MP neuron है। Inputs जोड़ो, threshold से compare करो, और output एक या ज़ीरो।'),
 ]),
 dict(k='list', h='MP neuron: structure aur *limitations*', say='अब structure और limitations, जो examiner सबसे ज़्यादा देखता है।', items=[
  dict(t='g: inputs ka sum', d='Sirf 0 ya 1 inputs, koi weight nahi', i='plus', say='पहला part g, सारे binary inputs का sum करता है। कोई weight नहीं, सब बराबर।'),
  dict(t='f: threshold function', d='Sum ≥ θ toh 1, warna 0', i='git-compare', say='दूसरा part f, sum को threshold से compare करता है। ज़्यादा या बराबर तो एक, वरना ज़ीरो।'),
  dict(t='AND aur OR ban jaate hain', d='AND: θ = n, OR: θ = 1', i='binary', say='इससे AND और OR gate बन जाते हैं। AND के लिए threshold सारे inputs के बराबर, OR के लिए सिर्फ़ एक।'),
  dict(t='Limitations', d='Weights nahi seekhta, sirf 0/1, XOR nahi kar sakta', i='circle-alert', say='Limitations: ये कुछ सीखता नहीं, threshold हाथ से set करना पड़ता है। सिर्फ़ ज़ीरो एक समझता है। और XOR इससे नहीं बनता। मतलब 1943 का neuron, 1943 जितना ही smart।'),
 ]),
 dict(k='compare', h='MP neuron vs *sigmoid neuron*', cols=['Point', 'MP neuron', 'Sigmoid neuron'], say='अब sigmoid neuron. ये modern वाला है। सीधे comparison देखते हैं, N25 में यही पूछा था।', items=[
  dict(t='Output', a='Sirf 0 ya 1', b='0 se 1 ke beech koi bhi value', say='Output: MP सिर्फ़ ज़ीरो या एक देता है। Sigmoid ज़ीरो से एक के बीच कुछ भी, जैसे 0.8, यानी अस्सी percent chance।'),
  dict(t='Curve', a='Step, achanak jump', b='S-shaped, smooth', say='MP का graph सीढ़ी जैसा, अचानक jump। Sigmoid का graph S जैसा, smooth। जैसे fan का regulator, धीरे धीरे speed बढ़ती है।'),
  dict(t='Weights', a='Nahi', b='Haan, seekhe jaate hain', say='Sigmoid में weights होते हैं जो training में सीखे जाते हैं।'),
  dict(t='Learning', a='Nahi', b='Gradient descent se', say='Smooth curve की वजह से gradient descent काम करता है। छोटा बदलाव, छोटा असर।'),
  dict(t='Problem', a='XOR nahi', b='Vanishing gradient', say='पर sigmoid की भी दिक्कत है, vanishing gradient। किनारों पे curve flat हो जाता है, तो सीखना slow।'),
 ]),
]),
dict(asked=4, title='Feed-forward vs feedback', short='Feed-forward', q=['u1-q2', 'u1-q6'], slides=[
 dict(k='flow', h='Feed-forward network: *sirf aage*', say='अब feed forward neural network। इसे BSP की assembly line समझो। माल एक तरफ़ से आता है, हर station पे काम होता है, दूसरी तरफ़ से steel निकलता है। माल कभी पीछे नहीं जाता।', items=[
  dict(t='Input layer', d='Data aata hai, calculation nahi', say='Input layer data लाती है, खुद कोई calculation नहीं करती।'),
  dict(t='Weighted sum + bias', d='Har hidden neuron', say='Hidden layer का हर neuron inputs को weights से multiply करता है, जोड़ता है, bias add करता है।'),
  dict(t='Activation', d='ReLU / sigmoid', say='फिर activation function, जैसे ReLU, ताकि network टेढ़े patterns भी सीख सके।'),
  dict(t='Output layer', d='Softmax se answer', say='Output layer final answer देती है।'),
  dict(t='Loss + backprop', d='Training me weights theek', say='Training में output की गलती निकालते हैं, और backpropagation से weights ठीक करते हैं।'),
 ]),
 dict(k='compare', h='Feed-forward vs *feedback*', cols=['Point', 'Feed-forward', 'Feedback (RNN)'], say='अब feedback network। ये assembly line नहीं, roundabout है। Output वापस loop में घूम के आता है।', items=[
  dict(t='Direction', a='Sirf aage, no loop', b='Loop hai', say='Feed forward में कोई loop नहीं, feedback में loop है।'),
  dict(t='Memory', a='Nahi', b='Haan, pichhla yaad', say='इसी loop की वजह से feedback network को पिछली बात याद रहती है।'),
  dict(t='Data', a='Image, table', b='Sentence, audio, stock price', say='इसलिए sequence वाले data के लिए feedback, जैसे sentence या audio।'),
  dict(t='Training', a='Backprop', b='BPTT', say='Training: feed forward में normal backprop, feedback में backprop through time।'),
  dict(t='Example', a='MLP, CNN', b='RNN, LSTM, Hopfield', say='Examples: MLP और CNN feed forward हैं, RNN और LSTM feedback। Exam में दोनों के diagram बनाना, feedback में loop वाला arrow ज़रूर।'),
 ]),
]),
dict(asked=4, title='Multilayer perceptron', short='MLP', q=['u1-q4'], slides=[
 dict(k='example', h='Ek perceptron sirf *seedhi line* kheenchta hai', i='map', tag='Desi example', say='अब Multilayer Perceptron, यानी MLP।', items=[
  dict(t='Bhilai ke map pe *Sector 6* aur *Sector 7* ke ghar alag karne hain', say='सोचो भिलाई के map पे Sector 6 और Sector 7 के घर अलग करने हैं, पर घर आपस में mixed हैं।'),
  dict(t='Ek seedhi line se nahi hoga', say='एक सीधी line से ये काम नहीं होगा। अकेला perceptron बस यही कर सकता है, बेचारा।'),
  dict(t='2-3 lines milake *tedhi boundary*: yahi MLP', say='पर दो तीन lines मिला के टेढ़ी boundary बना लो, तो हो जाएगा। यही MLP करता है, कई perceptrons को layers में जोड़ के।'),
 ]),
 dict(k='list', h='MLP ke *key points*', say='MLP के key points, short note के लिए।', items=[
  dict(t='Structure', d='Input → 1 ya zyada hidden layers → output, fully connected', i='network', say='Structure: input layer, एक या ज़्यादा hidden layers, और output layer। सब fully connected।'),
  dict(t='XOR solve', d='Hidden layer naye features banati hai', i='binary', say='सबसे famous बात: single perceptron XOR नहीं कर पाता, पर hidden layer आते ही XOR solve।'),
  dict(t='Non-linear activation zaroori', d='Bina iske 100 layers bhi = ek seedhi line', i='activity', say='Hidden layer में non linear activation ज़रूरी है। वरना सौ layers भी लगा दो, network एक सीधी line ही सोचेगा।'),
  dict(t='Universal approximation', d='Ek hidden layer + kaafi neurons = koi bhi function', i='infinity', say='Representation power: Universal Approximation Theorem कहता है कि एक hidden layer, अगर neurons काफ़ी हों, तो कोई भी continuous function approximate कर सकती है।'),
  dict(t='Limitations', d='Zyada parameters, overfitting, black box', i='circle-alert', say='Limitations: parameters बहुत, overfitting का खतरा, और समझना मुश्किल कि अंदर क्या हो रहा है।'),
 ]),
]),
dict(asked=4, title='Backpropagation aur training', short='Backprop', q=['u1-q3', 'u1-q7'], slides=[
 dict(k='example', h='Backprop = *post-match analysis*', i='trophy', tag='Desi example', say='अब Backpropagation। Unit 1 का सबसे भारी topic, पर story से आसान है।', items=[
  dict(t='Team match haar gayi', say='तुम्हारी cricket team match हार गई।'),
  dict(t='Coach result se *peeche ki taraf* jaata hai', say='Coach result से शुरू करके पीछे की तरफ़ जाता है।'),
  dict(t='Har player ko: *"tumhari wajah se itna nuksaan, itna sudhaaro"*', say='और हर player को बताता है, तुम्हारी वजह से इतना नुकसान हुआ, इतना सुधारो। Backprop भी यही करता है, हर weight को बताता है कि गलती में उसका कितना हिस्सा था।'),
 ]),
 dict(k='flow', h='Training loop: *step by step*', say='अब पूरा training loop, steps में।', items=[
  dict(t='Initialize', d='Chhote random weights', say='पहला, weights को छोटे random numbers दो। सब ज़ीरो मत रखना।'),
  dict(t='Forward pass', d='Input se output', say='दूसरा, forward pass, input से output निकालो।'),
  dict(t='Loss', d='Output vs sahi answer', say='तीसरा, loss निकालो, यानी output और सही answer का फ़र्क।'),
  dict(t='Backward pass', d='Chain rule se gradients', say='चौथा, backward pass। Chain rule से हर layer का gradient पीछे की तरफ़ निकालो।'),
  dict(t='Update', d='w = w − η × gradient', say='पाँचवाँ, update। नया weight बराबर पुराना weight minus learning rate गुणा gradient। यानी गलती कम करने की दिशा में छोटा कदम।'),
  dict(t='Repeat + validate', d='Epochs, early stopping', say='और ये कई epochs तक repeat करो। Validation loss बढ़ने लगे तो रुक जाओ।'),
 ]),
 dict(k='exam', h='Exam me aise likho', say='Exam में backprop का answer ऐसे लिखो।', items=[
  dict(t='Definition + kyun chahiye', say='पहले definition और ये क्यों चाहिए, क्योंकि हज़ारों weights हाथ से set नहीं होते।'),
  dict(t='Network diagram: forward arrows + error backward', say='फिर diagram, ऊपर forward arrows, नीचे error के backward arrows।'),
  dict(t='Algorithm ke steps + update rule', say='फिर algorithm के steps और update rule।'),
  dict(t='Advantages + limitations', say='और आख़िर में advantages और limitations, जैसे vanishing gradient।'),
 ]),
 dict(k='punch', h='Unit 1 *done*. Ab revision ki baari.', sub='Notes me har topic ka full 8-mark answer aur Hinglish Simple version hai', say='बस, Unit 1 ख़त्म! अब notes खोलो, एक बार revise करो, और Simple version पढ़ो। Exam में मिलते हैं, all the best!'),
]),
])
