V = dict(key='dl-u2', title='Optimization, activation, PCA and SVD', crumb='Semcrasher · Deep Learning · Unit 2', chapters=[
dict(asked=5, title='Gradient descent ke variants', short='Gradient descent', q=['u2-q2', 'u2-q6', 'u2-q7'], slides=[
 dict(k='title', tag='Unit 2 · Deep Learning', h='Optimization, *activation*, PCA aur SVD', sub='Gradient descent se SVD tak, bina formula ke dar ke', chips=['Gradient descent', 'Activation', 'Parameters', 'PCA', 'SVD'], i='mountain',
  say='Unit 2 में आपका स्वागत है! आज gradient descent, activation functions, parameters, PCA और SVD। Formula से डरना नहीं, आज हम सब कुछ story से समझेंगे।'),
 dict(k='example', h='Gradient descent = *andhere me pahadi se utarna*', i='mountain', tag='Desi example', say='सबसे repeated topic, gradient descent।', items=[
  dict(t='Raat hai, tum pahadi ke upar ho, kuch dikh nahi raha', say='सोचो रात है, तुम मैत्री बाग़ के पास किसी पहाड़ी के ऊपर हो, और अँधेरे में कुछ नहीं दिख रहा।'),
  dict(t='Sirf pair ke neeche ki *dhalaan* mehsoos hoti hai', say='बस पैर के नीचे की ढलान महसूस होती है।'),
  dict(t='Jidhar dhalaan neeche, udhar *chhota kadam*', say='तो तुम जिधर ढलान नीचे जा रही है, उधर एक छोटा कदम लेते हो। फिर check, फिर कदम।'),
  dict(t='Loss = pahadi, gradient = dhalaan, *learning rate = kadam ka size*', say='Loss पहाड़ी है, gradient ढलान है, और learning rate कदम का size। कदम बहुत बड़ा तो minimum के ऊपर से कूद जाओगे, बहुत छोटा तो पूरी रात लग जाएगी।'),
 ]),
 dict(k='compare', h='Batch vs SGD vs *mini-batch*', cols=['Type', 'Ek update me', 'Kaisa'], say='अब तीन तरीके, कितना data देख के एक कदम लेना है। इसे copy check करने वाली teacher से समझो।', items=[
  dict(t='Batch GD', a='Poora data', b='Smooth par slow, memory zyada', say='Batch: सारी साठ copies check करो, फिर एक बार तरीका बदलो। सही, पर बहुत slow।'),
  dict(t='SGD', a='Ek sample', b='Bahut tez, zig-zag, noisy', say='SGD: हर एक copy पे तुरंत तरीका बदल दो। तेज़, पर एक कमज़ोर copy देख के गलत दिशा भी ले सकते हो। Path zig zag।'),
  dict(t='Mini-batch', a='32 ya 64 samples', b='Dono ka balance, aaj yahi', say='Mini batch: आठ दस copies देख के बदलो। तेज़ भी, समझदार भी। आजकल यही चलता है।'),
 ]),
 dict(k='list', h='Momentum aur *NAG*', say='अब momentum और NAG, जो N25 में अलग से पूछा था।', items=[
  dict(t='Momentum', d='Pichhli speed bhi saath, zig-zag kam', i='bike', say='Momentum: साइकिल ढलान पे speed पकड़ लेती है। पिछले कदमों की direction याद रखो, जो दिशा बार बार सही है उसमें speed बढ़ती है। Zig zag कम।'),
  dict(t='γ ≈ 0.9', d='Pichhli velocity ka 90% rakho', i='gauge', say='Gamma लगभग 0.9, यानी पिछली speed का नब्बे percent साथ रखो।'),
  dict(t='NAG (Nesterov)', d='Pehle aage dekho, phir kadam', i='eye', say='NAG, momentum का smart version। पहले देखो कि आगे कहाँ पहुँचोगे, वहाँ का gradient लो, फिर कदम। यानी brake पहले से लगाना, overshoot कम।'),
 ]),
]),
dict(asked=5, title='Activation functions', short='Activation', q=['u2-q3'], slides=[
 dict(k='punch', h='Activation function = *masala*', sub='Bina iske 100 layers bhi sirf seedhi line sochti hain', say='Activation function को सब्ज़ी का मसाला समझो। बिना मसाले के कितना भी पकाओ, स्वाद एक ही। बिना activation के सौ layers भी एक सीधी line ही सोचेंगी।'),
 dict(k='list', h='Activation ke *types*', say='अब types, और हर एक की range और use।', items=[
  dict(t='Sigmoid', d='0 se 1, probability; problem: vanishing gradient', i='activity', say='Sigmoid: ज़ीरो से एक, probability के लिए। पर किनारों पे flat, तो vanishing gradient।'),
  dict(t='Tanh', d='−1 se 1, zero-centred', i='move-horizontal', say='Tanh: minus एक से एक, zero centred, sigmoid से थोड़ा बेहतर।'),
  dict(t='ReLU', d='Negative = 0, positive = wahi; hidden layers ka default', i='trending-up', say='ReLU: negative हो तो ज़ीरो, positive हो तो वही value। Simple, तेज़, hidden layers का default। बस कभी कभी neuron मर जाता है, dying ReLU।'),
  dict(t='Leaky ReLU', d='Negative pe chhota slope', i='trending-down', say='Leaky ReLU: negative side पे भी छोटा सा slope, ताकि neuron ना मरे।'),
  dict(t='Softmax', d='Output layer, multi-class probabilities, total 1', i='pie-chart', say='Softmax: output layer में, कई classes की probabilities, जिनका total एक। जैसे cat सत्तर percent, dog बीस, गाय दस।'),
 ]),
]),
dict(asked=4, title='Parameters vs hyperparameters', short='Parameters', q=['u2-q4'], slides=[
 dict(k='example', h='Chai banana seekh rahe ho', i='coffee', tag='Desi example', say='Parameters और hyperparameters। पाँच में से चार papers में आया है, free marks।', items=[
  dict(t='Kitni cheeni, kitni patti: *chakh ke khud seekhte ho* = parameters', say='चाय में कितनी चीनी और कितनी पत्ती, ये तुम चख के खुद सीखते हो। ये parameters हैं।'),
  dict(t='Gas kitni tez, kitni der ubaalna: *pehle se decide* = hyperparameters', say='पर गैस कितनी तेज़ और कितनी देर उबालना, ये पहले से decide करते हो। ये hyperparameters हैं।'),
 ]),
 dict(k='compare', h='Parameters vs *hyperparameters*', cols=['Point', 'Parameters', 'Hyperparameters'], say='Table बनाओ, examiner खुश।', items=[
  dict(t='Kaun set karta', a='Model khud', b='Hum, developer', say='Parameters model खुद सीखता है, hyperparameters हम set करते हैं।'),
  dict(t='Kab', a='Training ke dauraan', b='Training se pehle', say='Parameters training के दौरान बदलते हैं, hyperparameters training से पहले तय।'),
  dict(t='Examples', a='Weights, biases', b='Learning rate, epochs, batch size, layers', say='Examples: weights और biases parameters हैं। Learning rate, epochs, batch size, layers hyperparameters।'),
  dict(t='Tuning', a='Gradient descent', b='Grid search, random search', say='Hyperparameters tune करते हैं grid search या random search से, validation set पे check करके।'),
 ]),
]),
dict(asked=5, title='PCA', short='PCA', q=['u2-q1'], slides=[
 dict(k='example', h='10 subjects ke marks, *2 smart columns*', i='bar-chart-3', tag='Desi example', say='अब PCA, Principal Component Analysis।', items=[
  dict(t='100 students, 10 subjects ke marks: dimaag ghoom gaya', say='सौ students, दस subjects के marks। दस columns देख के दिमाग घूम जाएगा।'),
  dict(t='Theory wale subjects saath me upar-neeche hote hain', say='पर शायद सारे theory वाले subjects साथ में ऊपर नीचे होते हैं, और सारे practical वाले साथ में।'),
  dict(t='To 10 ki jagah 2 naye columns: *"theory dimaag"*, *"practical dimaag"*', say='तो दस columns की जगह दो नए columns बना लो। Information ज़्यादा नहीं गई, data छोटा हो गया। यही PCA है।'),
 ]),
 dict(k='flow', h='PCA ke *steps*', say='अब steps, जो exam में ज़रूर लिखने हैं।', items=[
  dict(t='Standardize', d='Sab features same scale', say='पहला, standardize, सब features एक scale पे।'),
  dict(t='Covariance matrix', d='Kaun saath badalta hai', say='दूसरा, covariance matrix, कौन से features साथ बदलते हैं।'),
  dict(t='Eigenvectors + eigenvalues', d='Direction + kitna variance', say='तीसरा, eigenvectors और eigenvalues। Eigenvector direction बताता है, eigenvalue बताता है उस direction में कितना variance।'),
  dict(t='Top k chuno', d='Sabse bade eigenvalues', say='चौथा, सबसे बड़े eigenvalues वाले k components रखो।'),
  dict(t='Project karo', d='Naye axes pe data', say='पाँचवाँ, data को इन नए axes पे project करो। PC1 सबसे ज़्यादा फैलाव वाली direction है।'),
 ]),
]),
dict(asked=4, title='SVD', short='SVD', q=['u2-q5'], slides=[
 dict(k='example', h='SVD = *ghumao, kheencho, ghumao*', i='circle-dot', tag='Desi example', say='Unit 2 का आख़िरी topic, SVD, Singular Value Decomposition।', items=[
  dict(t='Rangoli ka circle stencil lo', say='रंगोली का गोल stencil सोचो।'),
  dict(t='Ghumaya, ek taraf kheencha = *ellipse*, phir ghuma diya', say='पहले घुमाया, फिर एक तरफ़ से खींचा तो ellipse बन गया, फिर ellipse को घुमा दिया।'),
  dict(t='Koi bhi matrix A = *U Σ Vᵀ*', say='SVD कहता है, कोई भी matrix बस यही तीन काम है। A बराबर U sigma V transpose।'),
 ]),
 dict(k='list', h='Components aur *uses*', say='Components और applications।', items=[
  dict(t='V', d='Pehla rotation, input ki directions', i='rotate-ccw', say='V पहला rotation है।'),
  dict(t='Σ (sigma)', d='Singular values: kitna stretch, bade se chhote', i='move-diagonal', say='Sigma में singular values, हर direction में कितना stretch। हमेशा positive, बड़े से छोटे।'),
  dict(t='U', d='Doosra rotation, output ki directions', i='rotate-cw', say='U दूसरा rotation।'),
  dict(t='Uses', d='Image compression, PCA, noise removal, recommendations', i='sparkles', say='Uses: image compression, PCA निकालना, noise हटाना, और Netflix जैसा, आपको ये भी पसंद आएगा।'),
 ]),
 dict(k='punch', h='Unit 2 *done*. Formula se dosti ho gayi?', sub='SVD ka numerical notes me step by step hai', say='Unit 2 ख़त्म! Formula से थोड़ी दोस्ती हुई? SVD का numerical notes में step by step है, एक बार ज़रूर practice करना। All the best!'),
]),
])
