V = dict(key='dl-u3', title='Regularization and autoencoders', crumb='Semcrasher · Deep Learning · Unit 3', chapters=[
dict(asked=6, title='Autoencoders', short='Autoencoders', q=['u3-q1', 'u3-q6', 'u3-q7'], slides=[
 dict(k='title', tag='Unit 3 · Deep Learning', h='Regularization aur *autoencoders*', sub='Ratta maarne wale model ko samajhdaar kaise banayein', chips=['Autoencoder', 'Bias-variance', 'Early stopping', 'Augmentation', 'Batch norm'], i='shrink',
  say='Unit 3 में स्वागत है। ये unit एक ही सवाल के चारों तरफ़ घूमती है: model रट्टा ना मारे, सच में सीखे। चलो देखते हैं कैसे।'),
 dict(k='example', h='Autoencoder = *notes ko short points me compress*', i='message-square', tag='Desi example', say='सबसे पक्का topic, autoencoder। पाँच में से पाँच papers में आया है।', items=[
  dict(t='Dost ko 2 page notes bhejni hain, net slow hai', say='तुम्हें दोस्त को WhatsApp पे दो page के notes भेजने हैं, पर net slow है।'),
  dict(t='Tum *short points* banate ho = encoder', say='तो तुम notes को short points में compress करते हो। ये encoder है।'),
  dict(t='Dost points se *poori notes wapas likhta hai* = decoder', say='दोस्त उन points से पूरे notes वापस लिखता है। ये decoder है।'),
  dict(t='Same notes bane? Matlab points me *saari important baat* thi', say='अगर लगभग same notes बन गए, मतलब short points में सारी important बात थी। और मज़े की बात, इसमें कोई label नहीं चाहिए, input ही target है।'),
 ]),
 dict(k='flow', h='Autoencoder ka *architecture*', say='Diagram hourglass जैसा बनाना।', items=[
  dict(t='Input', d='Badi image ya data', say='बायें बड़ा input।'),
  dict(t='Encoder', d='Dheere dheere chhota', say='Encoder धीरे धीरे छोटा करता है।'),
  dict(t='Bottleneck (code)', d='Sabse chhota summary', say='बीच में bottleneck, सबसे छोटा, यही compressed code है।'),
  dict(t='Decoder', d='Wapas bada karta hai', say='Decoder वापस बड़ा करता है।'),
  dict(t='Output + loss', d='Original vs rebuilt ka fark', say='Output को original से compare करके reconstruction loss निकालते हैं, और उसे कम करते हैं।'),
 ]),
 dict(k='list', h='Types aur *regularization*', say='Types और regularization, क्योंकि ज़्यादा neurons दो तो autoencoder चालाक student की तरह बस copy कर देता है।', items=[
  dict(t='Sparse', d='Zyada neurons band rakhne ki shart', i='circle-off', say='Sparse: शर्त, ज़्यादातर neurons बंद रहें। हर neuron कोई ख़ास feature पकड़ता है।'),
  dict(t='Denoising', d='Gandi input do, saaf output maango', i='eraser', say='Denoising: input में जान बूझ के noise डालो और साफ़ output माँगो। पुरानी धुंधली photo साफ़ करने जैसा।'),
  dict(t='Contractive', d='Chhota badlav = code stable', i='lock', say='Contractive: input में छोटा बदलाव हो तो code ज़्यादा ना बदले।'),
  dict(t='PCA se rishta', d='Linear autoencoder = PCA', i='link', say='और PCA से रिश्ता: अगर autoencoder linear हो और squared error use करे, तो वो वही सीखता है जो PCA। यानी autoencoder PCA का non linear बड़ा भाई है।'),
  dict(t='Uses', d='Compression, denoising, anomaly detection', i='shield-check', say='Uses: compression, denoising, और anomaly detection, जैसे bank fraud पकड़ना।'),
 ]),
]),
dict(asked=4, title='Bias-variance aur regularization', short='Bias-variance', q=['u3-q2'], slides=[
 dict(k='compare', h='Teen type ke *students*', cols=['Student', 'Kya kiya', 'Matlab'], say='Bias variance tradeoff। तीन students सोचो।', items=[
  dict(t='Pehla', a='Sirf chapter ke naam padhe', b='*High bias*, underfitting', say='पहले ने सिर्फ़ chapter के नाम पढ़े। हर सवाल में वही दो line। ये high bias है, underfitting।'),
  dict(t='Doosra', a='PYQ word-to-word ratte', b='*High variance*, overfitting', say='दूसरे ने PYQ word to word रटे। Same सवाल आए तो full marks, थोड़ा twist तो ज़ीरो। ये high variance है, overfitting।'),
  dict(t='Teesra', a='Concept samjha', b='*Balance*, sweet spot', say='तीसरे ने concept समझा। हर सवाल में ठीक marks। यही balance है।'),
 ]),
 dict(k='list', h='Regularization ke *tareeke*', say='Regularization model को ज़्यादा complex होने से रोकता है, यानी variance कम करता है।', items=[
  dict(t='L2 (ridge / weight decay)', d='Bade weights pe penalty', i='weight', say='L2 या ridge: बड़े weights पे penalty, weights छोटे रहते हैं।'),
  dict(t='L1 (lasso)', d='Kai weights zero, faltu features hat jaate', i='scissors', say='L1 या lasso: कई weights ज़ीरो, फ़ालतू features हट जाते हैं।'),
  dict(t='Dropout', d='Training me random neurons band', i='shuffle', say='Dropout: training में random neurons बंद, ताकि network किसी एक neuron पे depend ना करे। Group project में हर बार अलग लोग गायब, तो सबको सब आना चाहिए।'),
  dict(t='Data augmentation', d='Zyada variety ka data', i='copy', say='Data augmentation: ज़्यादा variety का data, तो रटना मुश्किल।'),
 ]),
]),
dict(asked=2, title='Early stopping', short='Early stopping', q=['u3-q8'], slides=[
 dict(k='example', h='Exam ki raat ka *samajhdaar student*', i='moon', tag='Desi example', say='Early stopping, N25 में अलग से पूछा था।', items=[
  dict(t='Pehle 3 ghante: mock test ke marks *badh rahe*', say='Exam की रात पहले तीन घंटे सब समझ आ रहा है, mock test के marks बढ़ रहे हैं।'),
  dict(t='4th ghante se dimaag thak gaya, marks *girne lage*', say='चौथे घंटे से दिमाग थक गया, बस lines रट रहे हो, mock के marks गिरने लगे।'),
  dict(t='Samajhdaar student: *kitaab band*, 3 ghante wali taiyari rakho', say='समझदार student यहाँ किताब बंद करके सो जाता है। Early stopping यही करता है।'),
 ]),
 dict(k='flow', h='Early stopping *kaise kaam karta hai*', say='Steps।', items=[
  dict(t='Train + validation split', say='Data को training और validation में बाँटो।'),
  dict(t='Ek epoch train', say='एक epoch train करो।'),
  dict(t='Validation loss check', say='Validation loss check करो।'),
  dict(t='Best ho toh save', say='अब तक का सबसे कम हो, तो ये weights save करो।'),
  dict(t='Patience khatam toh stop', d='Jaise 5 epochs', say='पाँच epochs तक सुधार नहीं हुआ, यानी patience ख़त्म, तो training बंद।'),
  dict(t='Best weights wapas', say='और best weights वापस load करो। Graph में validation loss का U shape और सबसे नीचे वाले point पे लिखो, stop here।'),
 ]),
]),
dict(asked=3, title='Data augmentation', short='Augmentation', q=['u3-q3'], slides=[
 dict(k='example', h='Ek PYQ ko *5 tarah badal ke* practice', i='files', tag='Desi example', say='Data augmentation।', items=[
  dict(t='Sirf 10 PYQ hain', say='तुम्हारे पास सिर्फ़ दस PYQ हैं।'),
  dict(t='Har question ke numbers aur wording badal ke practice', say='तुम हर सवाल के numbers और wording बदल के practice करते हो।'),
  dict(t='10 papers se *50 papers* jitni practice', say='अब दस papers से पचास papers जितनी practice हो गई। Data augmentation यही है।'),
 ]),
 dict(k='compare', h='Image vs *text* augmentation', cols=['', 'Image', 'Text'], say='Image और text, दोनों की techniques।', items=[
  dict(t='1', a='Flip, rotate', b='Synonym replace', say='Image में flip और rotate। Text में synonym, जैसे बहुत अच्छा को काफ़ी बढ़िया।'),
  dict(t='2', a='Crop, zoom, shift', b='Random insert / delete', say='Image में crop, zoom, shift। Text में random word डालना या हटाना।'),
  dict(t='3', a='Brightness, colour, noise', b='Swap, back-translation', say='Image में brightness और noise। Text में words swap, और back translation, English से हिंदी फिर वापस English।'),
  dict(t='Dhyaan', a='6 ghumao toh 9!', b='Meaning na badle', say='पर ध्यान रहे, label नहीं बदलना चाहिए। Digit छह को उल्टा घुमाओ तो नौ बन जाता है!'),
 ]),
]),
dict(asked=3, title='Batch normalization aur attention', short='Batch norm', q=['u3-q5', 'u3-q4'], slides=[
 dict(k='example', h='Batch norm = *sab marks percentage me*', i='percent', tag='Desi example', say='Batch normalization, अब तीन papers में आ चुका है।', items=[
  dict(t='Har teacher alag scale: 10, 25, 100 me se', say='हर teacher अलग scale पे marks देती है, कोई दस में से, कोई सौ में से।'),
  dict(t='Compare karna mushkil', say='Principal को compare करना मुश्किल।'),
  dict(t='Sab ko *percentage* me badlo: sab easy', say='सबको percentage में बदल दो, सब easy। Batch norm हर layer के input को ऐसे ही common scale पे लाता है।'),
 ]),
 dict(k='list', h='Batch norm: *steps aur fayde*', say='Steps और फ़ायदे।', items=[
  dict(t='Steps', d='Mean → variance → normalize → scale γ, shift β', i='list-ordered', say='Steps: batch का mean, फिर variance, फिर normalize, फिर दो सीखे गए numbers gamma और beta से scale और shift।'),
  dict(t='Problem solve', d='Internal covariate shift', i='shuffle', say='ये internal covariate shift solve करता है, यानी हर layer के inputs का बदलता scale।'),
  dict(t='Fayde', d='Tez training, bada learning rate, thoda regularization', i='zap', say='फ़ायदे: training तेज़, बड़ा learning rate, और थोड़ा regularization भी।'),
  dict(t='Attention (bonus)', d='Answer likhte waqt notes ke relevant hisse pe dhyaan', i='eye', say='और attention mechanism: answer लिखते वक़्त पूरे notes खुले रखो, पर हर line लिखते समय सिर्फ़ relevant हिस्से पे ध्यान दो। Translation और image captioning में यही use होता है।'),
 ]),
 dict(k='punch', h='Unit 3 *done*. Model bhi samajhdaar, tum bhi.', sub='Har topic ka graph notes me hai, ek baar bana ke dekho', say='Unit 3 ख़त्म! अब model भी समझदार, और तुम भी। Notes में graphs ज़रूर देखो, exam में diagram से marks पक्के। All the best!'),
]),
])
