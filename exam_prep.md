# İmtahana hazırlıq: Python ilə AI tətbiqlərinin yaradılması

Bu sənəd kurs boyu keçdiyimiz bütün mövzuları əhatə edir. Hər fəsildə mövzular, hər mövzudan sonra isə açıq suallar var. Cavabları öz sözlərinizlə, misallarla izah etməyə çalışın. Mümkün olan yerdə dərs notebook-larına qayıdıb kodu yenidən işə salın.

**Necə istifadə etməli:**

- Hər sualı əvvəlcə materiala baxmadan cavablandırın.
- Cavab verə bilmədiyiniz sualları qeyd edin və həmin dərsin materialına qayıdın.
- «Niyə?» suallarında yalnız tərifi yox, səbəbi də izah edin.

---

## Mündəricat

1. Süni intellektə və Data Science-ə giriş (Dərs 1)
2. Data Science əsasları: NumPy, pandas, statistika, matplotlib (Dərs 2)
3. Reqressiya və metrikalar (Dərs 3)
4. Regulyarizasiya, qərar ağacları və ansambllar (Dərs 4)
5. Neyron şəbəkələrinin əsasları (Dərs 5)
6. PyTorch: sıfırdan MNIST-ə qədər (Dərs 6)
7. Kompüter görməsi: konvolyusiya şəbəkələri (Dərs 7–8)
8. Təbii dilin emalı (NLP) (Dərs 9)
9. Müəllimsiz öyrənmə və tövsiyə sistemləri (Dərs 10)
10. Böyük dil modelləri (LLM) və OpenAI API (Dərs 11)

---

## Fəsil 1. Süni intellektə və Data Science-ə giriş

### 1.1. Süni intellekt nədir? Paradiqmalar

1. Süni intellekt (AI) nədir? Öz sözlərinizlə tərif verin.
2. Qaydalara əsaslanan (klassik) proqram ilə öyrənən proqram arasında fərq nədir? Eyni məsələnin iki həll yoluna misal göstərin.
3. Şahmat proqramı öyrənmədiyi halda niyə AI sayılır?
4. Proqram hazır ssenari üzrə cavab verirsə, bu mütləq AI-dırmı? Niyə?
5. AI-nin inkişaf tarixindəki üç mərhələni (qaydalar, öyrənmə, generasiya) sadalayın və hər birinə misal göstərin.
6. Niyə yeni yanaşmalar köhnələri tam əvəz etmədi? Bu gün qaydalara əsaslanan sistemlər harada işlədilir?

### 1.2. AI, Machine Learning və Data Science

1. Machine Learning (ML) nədir? Onu ənənəvi proqramlaşdırmadan nə fərqləndirir?
2. ML layihəsinin beş mərhələsini ardıcıllıqla sadalayın.
3. Data Science nədir və onun məqsədi nədir?
4. Niyə Data Science həmişə ML tələb etmir? Biznesdən misal göstərin.
5. AI, ML və Data Science bir-biri ilə necə əlaqəlidir? Fərqləri funksiya baxımından izah edin.
6. «Mağazanın aylıq satış hesabatı», «spam filtri» və «özü idarə olunan robot» məsələləri hansı istiqamətə daha yaxındır? Əsaslandırın.

### 1.3. Maşın öyrənməsinin növləri

1. Nəzarətli öyrənmə (supervised learning) nədir? Datada nə mütləq olmalıdır?
2. Nəzarətli öyrənmənin iki əsas məsələsi hansılardır? Klassifikasiya ilə reqressiyanın fərqini misallarla izah edin.
3. Nəzarətsiz öyrənmə (unsupervised learning) nədir? Hansı məsələlərdə işlədilir?
4. Gücləndirmə ilə öyrənmə (reinforcement learning) nədir? Agent, mühit və mükafat anlayışlarını izah edin.
5. Gücləndirmə ilə öyrənmənin real tətbiqlərinə iki misal göstərin.
6. «Ev qiymətinin proqnozu», «müştərilərin qruplara bölünməsi» və «oyun botu» hansı öyrənmə növünə aiddir?
7. Bir məsələ eyni zamanda həm nəzarətli, həm də nəzarətsiz yolla həll oluna bilərmi? Misal göstərin.

### 1.4. Dataset, əlamətlər (features) və hədəf (target)

1. Dataset nədir? Cədvəldə sətir və sütun nəyi ifadə edir?
2. Əlamət (feature) nədir? Ev qiymətinin proqnozu üçün üç əlamət göstərin.
3. Hədəf əlamət (target) nədir? `X` və `y` işarələri nəyi bildirir?
4. Hansı halda bir sütun həm feature, həm də target ola bilər?
5. Ədədi və kateqorial əlamətlər arasında fərq nədir?
6. Niyə target sütunu feature-lərin arasına daxil edilməməlidir?

### 1.5. Jupyter Notebook və JupyterLab

1. Jupyter Notebook nədir və niyə Data Science-də geniş istifadə olunur?
2. Jupyter Notebook ilə JupyterLab arasında fərq nədir?
3. Code xanası ilə Markdown xanası arasında fərq nədir?
4. Redaktə rejimi ilə komanda rejimi arasında fərq nədir? Rejimlər arasında necə keçid edilir?
5. Xanaları fərqli ardıcıllıqla işə salanda hansı problem yarana bilər?
6. Kernel nədir? Onu yenidən başlatmaq (restart) nə vaxt lazımdır?
7. Virtual mühit (`venv`) nədir və niyə hər layihə üçün ayrıca mühit yaradırıq?

---

## Fəsil 2. Data Science əsasları: NumPy, pandas, statistika, matplotlib

### 2.1. Python siyahısı, ndarray, Series və DataFrame

1. Python siyahısı (`list`) ilə NumPy `ndarray` arasında fərq nədir? Niyə `ndarray` daha sürətlidir?
2. C++ massivi ilə `ndarray` arasında hansı oxşarlıq var?
3. pandas `Series` nədir? Onun `ndarray`-dən fərqi nədir?
4. `DataFrame` nədir? `Series` ilə əlaqəsi necədir?
5. CSV və Excel faylını pandas ilə necə oxuyur və yazırıq? Hansı funksiyalardan istifadə olunur?
6. `head`, `tail` və `sample` metodları nə edir? Hansı halda `sample` daha faydalıdır?
7. `info()` və `describe()` metodları hansı məlumatı göstərir?
8. Yeni dataset açanda ilk olaraq hansı yoxlamaları edərdiniz?

### 2.2. Mərkəzi meyl ölçüləri

1. Təsadüfi kəmiyyət nədir? Diskret və kəsilməz təsadüfi kəmiyyətə misal göstərin.
2. Ədədi orta necə hesablanır? Onun əsas çatışmazlığı nədir?
3. Moda nədir? Hansı halda yeganə moda olmur?
4. Mediana necə tapılır? Cüt sayda element olanda necə hesablanır?
5. Maaş datasında bir milyonçu varsa, orta və mediana necə dəyişər? Hansı göstərici daha düzgündür?
6. Kateqorial data üçün hansı mərkəzi meyl ölçüsündən istifadə etmək olar?

### 2.3. Səpələnmə ölçüləri

1. Dispersiya nədir və necə hesablanır?
2. Niyə dispersiyanın düsturunda fərqlər kvadrata yüksəldilir?
3. Standart kənarlaşma nədir? Dispersiyadan nə ilə fərqlənir və niyə daha rahat oxunur?
4. Seçmə (sample) və baş toplum (population) dispersiyası arasında fərq nədir (`n` və `n−1`)?
5. Eyni ortası olan iki qrupun standart kənarlaşması fərqlidirsə, bu nə deməkdir?

### 2.4. Paylanmalar

1. Bərabər (uniform) paylanma nədir? Real həyatdan misal göstərin.
2. Normal paylanmanın formasını və əsas parametrlərini təsvir edin.
3. «68–95–99.7» qaydası nəyi bildirir?
4. Puasson paylanması hansı məsələlər üçün istifadə olunur? Onun parametri nəyi ifadə edir?
5. Histoqrama baxaraq paylanmanın növünü necə müəyyən etmək olar?
6. Niyə bir çox ML alqoritmi datanın normal paylandığını «sevir»?

### 2.5. Kovariasiya və korrelyasiya

1. Kovariasiya nədir? Müsbət, mənfi və sıfıra yaxın kovariasiya nə deməkdir?
2. Korrelyasiya kovariasiyadan nə ilə fərqlənir? Niyə korrelyasiya daha rahat oxunur?
3. Korrelyasiya əmsalı hansı aralıqda dəyişir? `+1`, `−1` və `0` nə deməkdir?
4. Korrelyasiya səbəbiyyət deməkdirmi? Misalla izah edin.
5. Sıfır korrelyasiya iki dəyişən arasında heç bir əlaqə olmadığını göstərirmi?
6. Korrelyasiya matrisindən feature seçimində necə istifadə etmək olar?

### 2.6. matplotlib ilə vizuallaşdırma

1. Funksiyanın qrafikini çəkmək üçün hansı addımlar lazımdır?
2. Histoqram nəyi göstərir? Sütunların (bins) sayı nəticəyə necə təsir edir?
3. Dairəvi diaqram nə vaxt uyğundur, nə vaxt uyğun deyil?
4. Box-plot hansı göstəriciləri əks etdirir? Onda outlier necə görünür?
5. Nöqtəli diaqram (scatter plot) hansı sual üçün istifadə olunur?
6. Sütun diaqramı ilə histoqram arasında fərq nədir?
7. «İki dəyişən arasındakı əlaqə», «kateqoriyalar üzrə müqayisə» və «paylanma» üçün hansı qrafikləri seçərdiniz?

---

## Fəsil 3. Reqressiya və metrikalar

### 3.1. Reqressiya məsələsi

1. Reqressiya məsələsi nədir? Klassifikasiyadan fərqi nədir?
2. Real həyatdan və AI-dən reqressiya məsələlərinə üç misal göstərin.
3. Scatter plot-a baxaraq reqressiya modelinin uyğun olub-olmadığını necə müəyyən etmək olar?
4. Model yalnız gördüyü data qədər ağıllıdır. Bu fikri ekstrapolyasiya misalı ilə izah edin.
5. Proqnoz (prediction) nədir? Öyrədilmiş model yeni obyekt üçün necə proqnoz verir?

### 3.2. Sadə xətti reqressiya (Simple Linear Regression)

1. Düz xəttin tənliyi `y = w·x + b`-də `w` və `b` nəyi ifadə edir?
2. Xəta (error / residual) nədir? Onu qrafikdə necə göstərmək olar?
3. «Ən yaxşı xətt» nə deməkdir? Kompüter onu hansı meyara görə seçir?
4. `w` mənfi olarsa, bu nə deməkdir?
5. `LinearRegression` modelini öyrətmək üçün scikit-learn-də hansı addımlar lazımdır?
6. `w`-ni əl ilə axtarmaq (cəhd-səhv) ilə modelin onu tapması arasında fərq nədir?

### 3.3. Çox dəyişənli və polinomial reqressiya

1. Çox dəyişənli xətti reqressiya (Multiple Linear Regression) nədir? Onun tənliyini yazın.
2. Çox dəyişənli modeldə hər əmsal (`w₁`, `w₂`, …) nəyi bildirir?
3. Polinomial reqressiya nədir? Niyə ona yenə də «xətti» model deyilir?
4. `PolynomialFeatures(degree=2)` iki feature-dən hansı yeni feature-ləri yaradır?
5. Polinomial modelin dərəcəsini çox böyütsək, nə baş verər?
6. Polinomial model həmişə xətti modeldən yaxşıdırmı? Niyə?
7. Datada sətirlərin sayı (10, 20, 50) modelin keyfiyyətinə necə təsir edir?

### 3.4. Metrikalar: MAE, MSE, R²

1. Metrika nədir və niyə lazımdır?
2. Niyə xətaları sadəcə toplamaq olmaz?
3. MAE necə hesablanır və necə oxunur? Onun ölçü vahidi nədir?
4. MSE necə hesablanır? MAE-dən əsas fərqi nədir?
5. Bir outlier MAE və MSE-yə necə təsir edir? Niyə MSE outlier-ə daha həssasdır?
6. R² nəyi göstərir? «Ağılsız model» (hər zaman ortanı proqnozlaşdıran model) ilə əlaqəsini izah edin.
7. R² = 1, R² = 0 və R² < 0 nə deməkdir?
8. Hansı halda MAE-ni, hansı halda MSE-ni seçərdiniz?

### 3.5. Loss və cost funksiyası

1. Loss funksiyası nədir?
2. Loss funksiyası ilə cost funksiyası arasında fərq nədir?
3. Metrika ilə loss arasında fərq nədir? Eyni funksiya həm metrika, həm loss ola bilərmi?
4. Xətti reqressiyada cost funksiyasının qrafiki (`w`-dən asılılıq) hansı formadadır və niyə?
5. Öyrənmənin əsas məqsədi cost funksiyası baxımından necə ifadə olunur?

---

## Fəsil 4. Regulyarizasiya, qərar ağacları və ansambllar

### 4.1. Overfitting, underfitting, train və test

1. Overfitting nədir? «İmtahan üçün cavabları əzbərləyən tələbə» analogiyası ilə izah edin.
2. Underfitting nədir və necə tanınır?
3. Niyə datanı train və test hissələrinə bölürük?
4. Train xətası kiçik, test xətası böyükdürsə, bu nəyi göstərir?
5. Hər iki xəta böyükdürsə, model haqqında nə demək olar?
6. `train_test_split`-də `random_state` parametri nəyə lazımdır?
7. Bias-variance anlayışlarını sadə dillə izah edin.

### 4.2. Regulyarizasiya: Ridge (L2) və Lasso (L1)

1. Regulyarizasiya nədir və hansı problemi həll edir?
2. Ridge (L2) regulyarizasiyası cost funksiyasına nə əlavə edir?
3. Lasso (L1) regulyarizasiyası Ridge-dən nə ilə fərqlənir?
4. Niyə Lasso bəzi əmsalları tam sıfıra endirir, Ridge isə endirmir? L1 və L2-nin formasını izah edin.
5. `alpha` parametri böyüyəndə əmsallar və model necə dəyişir?
6. Hansı halda Lasso faydalı feature seçimi alətinə çevrilir?
7. `alpha` çox böyük olduqda Ridge modelində nə baş verir?

### 4.3. Əlamətlərin miqyaslanması

1. Niyə sütunları eyni miqyasa gətiririk?
2. `StandardScaler` datanı necə çevirir?
3. Regulyarizasiyada scaler unudulsa, nə baş verər?
4. Niyə scaler yalnız train datası üzərində `fit` edilməlidir?
5. Qərar ağacları üçün miqyaslama lazımdırmı? Niyə?

### 4.4. Qərar ağacı (Decision Tree)

1. Qərar ağacı necə işləyir? Onu addım-addım təsvir edin.
2. Entropiya nədir və necə hesablanır?
3. Entropiya nə vaxt maksimum, nə vaxt sıfır olur?
4. Information Gain nədir? Ağac bölgü üçün feature-u necə seçir?
5. Dərinliyi 3 olan ağacın qərar yolunu sözlə necə oxuyarsınız?
6. Niyə çox dərin ağac datanı «əzbərləyir»? Bunun qarşısını necə almaq olar?
7. Ağacın dərinliyi artdıqca train və test xətası necə dəyişir?
8. Qərar ağacının üstünlükləri və çatışmazlıqları hansılardır?

### 4.5. Random Forest və Gradient Boosting

1. Random Forest nədir? Niyə bir ağac əvəzinə «meşə» istifadə olunur?
2. Random Forest-də ağaclar bir-birindən nə ilə fərqlənir (bootstrap, təsadüfi feature-lər)?
3. Bagging ilə boosting arasında fərq nədir?
4. Gradient Boosting-də hər növbəti ağac nəyi öyrənir?
5. XGBoost nədir və onu adi Gradient Boosting-dən nə fərqləndirir?
6. Boosting-də learning rate çox kiçik və ya çox böyük olanda nə baş verir?
7. Linear, Ridge, Lasso, ağac, Random Forest və boosting modellərindən hansını nə vaxt seçərdiniz?

---

## Fəsil 5. Neyron şəbəkələrinin əsasları

### 5.1. Süni neyron və aktivasiya funksiyaları

1. Süni neyron necə qurulub? Giriş, çəki, bias və çıxışı izah edin.
2. Niyə aktivasiya funksiyası lazımdır? Aktivasiyasız bir neçə xətti qatın nəticəsi nəyə bərabərdir (`W₂(W₁x) = (W₂W₁)x`)?
3. Step, sigmoid, tanh və ReLU funksiyalarının düsturlarını və qiymət aralığını yazın.
4. Niyə ReLU sigmoid-i əvəz etdi? Sigmoid-in «doyma» (saturation) problemini izah edin.
5. Çıxış qatında reqressiya, ikili və çoxsinifli klassifikasiya üçün hansı aktivasiyadan istifadə olunur?
6. `tanh` ilə `ReLU` eyni şəbəkədə `sin(x)` funksiyasını necə yaxınlaşdırır? Fərq nədir?

### 5.2. Perseptron və XOR problemi

1. Rosenblatt perseptronu (1958) necə qurulub?
2. Perseptron necə öyrənir? Öyrənmə qaydasını izah edin.
3. XOR problemi nədir və niyə bir perseptron onu həll edə bilmir?
4. Xətti ayrıla bilən (linearly separable) data nə deməkdir?
5. Çoxqatlı perseptron (MLP) XOR-u necə həll edir? Gizli qatın rolu nədir?
6. Universal yaxınlaşma (universal approximation) teoremi nəyi deyir?
7. Dense qatda parametr sayı necə hesablanır? `784 → 128 → 10` şəbəkəsi üçün hesablayın.

### 5.3. Forward və backward propagation

1. Forward propagation zamanı hər qatda hansı iki addım icra olunur?
2. `z = W·a + b` düsturunda hər hərf nəyi bildirir?
3. Backpropagation-un əsas ideyası nədir? Zəncir qaydası (chain rule) burada necə istifadə olunur?
4. Qatın «xəta siqnalı» (δ) nədir?
5. Sigmoid və Binary Cross-Entropy birlikdə olduqda son qatın xəta siqnalı niyə `ŷ − y`-ə bərabər olur?
6. Gradient check nədir və nə üçün lazımdır?
7. İtən qradiyent (vanishing gradient) problemi nədir və niyə yaranır?

### 5.4. Loss funksiyaları

1. Neyron şəbəkədə loss funksiyası nəyi ölçür?
2. Reqressiya üçün hansı loss funksiyası istifadə olunur?
3. Binary Cross-Entropy-nin düsturunu yazın və izah edin.
4. Niyə klassifikasiyada MSE əvəzinə cross-entropy istifadə edirik?
5. Loss azalır, amma test accuracy artmırsa, bu nəyi göstərə bilər?

### 5.5. Optimizasiya: Gradient Descent və optimizer-lər

1. Gradient descent nədir? `θ ← θ − η∇L(θ)` düsturunu izah edin.
2. Learning rate (η) çox kiçik və ya çox böyük olanda nə baş verir?
3. Batch GD, SGD və mini-batch GD arasında fərq nədir? Hər birinin üstünlük və çatışmazlıqları hansılardır?
4. Epoch, batch və iteration anlayışlarını fərqləndirin.
5. Momentum nədir və hansı problemi həll edir?
6. RMSprop nə edir?
7. Adam optimizer-i niyə bu gün ən çox istifadə olunan default seçimdir?
8. Lokal minimum və yəhər nöqtəsi (saddle point) nədir? Optimizer-lər onlardan necə çıxır?

### 5.6. TensorFlow Playground və Keras

1. TensorFlow Playground-da «Circle» datasını linear aktivasiya ilə niyə həll etmək mümkün deyil?
2. XOR datasını həll etmək üçün minimum neçə gizli neyron lazımdır? Niyə?
3. Playground-da overfitting-i necə görmək olar? Training və test loss nə göstərir?
4. Keras-da modeli qurmaq, kompilyasiya etmək və öyrətmək üçün əsas üç addım hansılardır?
5. `model.compile()` funksiyasına hansı parametrlər verilir və nə üçün?

---

## Fəsil 6. PyTorch: sıfırdan MNIST-ə qədər

### 6.1. Tensorlar

1. Tensor nədir? Skalyar, vektor və matrislə əlaqəsini izah edin.
2. PyTorch tensoru ilə NumPy massivi arasında fərq nədir? Onlar yaddaşı necə paylaşa bilər?
3. `torch.zeros`, `torch.ones`, `torch.rand`, `torch.arange` funksiyaları nə yaradır?
4. Element-element vurma (`*`) ilə matris vurması (`@`) arasında fərq nədir?
5. Broadcasting nədir? Hansı halda iki fərqli shape-li tensor toplana bilər?
6. `reshape` və `flatten` nə edir? `(64, 1, 28, 28)` tensoru flatten-dən sonra hansı shape alır?
7. Tensoru CPU-dan GPU-ya necə köçürürük və bu niyə lazımdır?

### 6.2. Autograd və öyrətmə dövrü

1. Autograd nədir? `requires_grad=True` nə edir?
2. `loss.backward()` çağırılanda nə baş verir?
3. Niyə hər addımdan əvvəl `optimizer.zero_grad()` çağırılmalıdır?
4. Öyrətmə dövrünün (training loop) əsas addımlarını ardıcıllıqla yazın.
5. Modeli əl ilə öyrətmək ilə `nn` və `optim` modullarından istifadə arasında fərq nədir?
6. `torch.no_grad()` nə vaxt və niyə istifadə olunur?

### 6.3. `nn.Module`, logits və softmax

1. Öz neyron şəbəkəmizi `nn.Module` class-ı ilə necə yazırıq? `__init__` və `forward` metodlarının rolu nədir?
2. `nn.Sequential` nədir və nə vaxt rahatdır?
3. Logits nədir?
4. Softmax logits-i nəyə çevirir? Niyə ehtimalların cəmi 1-ə bərabər olur?
5. Niyə `nn.CrossEntropyLoss` istifadə edərkən modelin sonuna softmax əlavə etmirik?
6. Şəbəkə class-ı necə seçir (`argmax`)?

### 6.4. Data: Dataset və DataLoader

1. MNIST dataseti nədir? Şəkillərin ölçüsü və siniflərin sayı neçədir?
2. `transforms.ToTensor()` və `Normalize` nə edir?
3. `DataLoader` nəyə lazımdır? `batch_size` və `shuffle` parametrlərini izah edin.
4. Niyə train datası qarışdırılır (shuffle), test datası isə yox?
5. Bir batch-in shape-i `(64, 1, 28, 28)`-dirsə, hər ölçü nəyi bildirir?

### 6.5. MLP və CNN müqayisəsi, augmentation

1. MNIST üçün MLP necə qurulur? Onun əsas problemi nədir?
2. CNN MLP-dən nə ilə üstündür?
3. Data augmentation nədir? MNIST üçün hansı augmentation-lar məntiqlidir, hansılar yox?
4. Niyə üfüqi çevirmə (horizontal flip) rəqəmlər üçün pis fikirdir?
5. Birinci konvolyusiya qatının filtrlərini vizuallaşdıranda nə görürük?
6. Modelin hansı rəqəmlərdə səhv etdiyini necə analiz etmək olar?

### 6.6. Modeli saxlamaq və tətbiqdə istifadə

1. `state_dict` nədir?
2. Niyə bütün modeli yox, yalnız `state_dict`-i saxlayırıq? Yükləyəndə nə lazım olur?
3. `model.eval()` və `model.train()` rejimləri arasında fərq nədir?
4. İstifadəçinin çəkdiyi rəqəmi modelə verməzdən əvvəl şəkil necə hazırlanmalıdır?
5. Fashion-MNIST-ə keçəndə kodda nəyi dəyişmək lazımdır və hansı yeni çətinliklər yaranır?

---

## Fəsil 7. Kompüter görməsi: konvolyusiya şəbəkələri

### 7.1. Kompüter şəkli necə görür?

1. Kompüter üçün şəkil nədir? Qara-ağ və rəngli (RGB) şəkil necə saxlanılır?
2. Computer Vision-da üç əsas tapşırıq hansılardır (classification, detection, segmentation)? Fərqlərini izah edin.
3. Niyə adi tam əlaqəli şəbəkə (MLP) şəkillər üçün yaramır? Parametr sayı baxımından izah edin.
4. CIFAR-10 dataseti nədir? Şəkillərin ölçüsü və siniflər hansılardır?
5. Hubel və Wiesel-in kəşfi CNN ideyasına necə təsir etdi?

### 7.2. Konvolyusiya, filtrlər və pooling

1. Konvolyusiya əməliyyatı necə işləyir? 5×5 şəkil və 3×3 filtr misalında izah edin.
2. Filtr (kernel) nədir? Kənar (edge) aşkarlayan filtrə misal göstərin.
3. Stride və padding parametrləri nə edir?
4. Konvolyusiyadan sonra çıxışın ölçüsü necə hesablanır?
5. Pooling (max pooling) nə edir və niyə lazımdır?
6. Niyə ilk qatlar sadə detalları (kənar, rəng), son qatlar isə mürəkkəb obyektləri tanıyır?
7. Tipik CNN arxitekturası hansı bloklardan ibarətdir?
8. Konvolyusiya qatında parametr sayı necə hesablanır?

### 7.3. Çoxsinifli klassifikasiya: softmax və cross-entropy

1. İkili və çoxsinifli klassifikasiya arasında fərq nədir? Hər biri üçün hansı aktivasiya istifadə olunur?
2. Softmax-ın düsturunu yazın və izah edin.
3. Categorical cross-entropy nəyi ölçür?
4. Model düzgün sinfə 0.9, yanlış sinfə 0.9 ehtimal verəndə loss necə fərqlənir?
5. Confusion matrix nədir və ondan nə öyrənmək olar?

### 7.4. Batching və normallaşdırma

1. Batch ölçüsü öyrətməyə necə təsir edir (sürət, yaddaş, keyfiyyət)?
2. Batch Normalization nədir? Hər batch üçün hansı 4 addım icra olunur?
3. BatchNorm hansı problemləri həll edir?
4. Layer Normalization BatchNorm-dan nə ilə fərqlənir?
5. Niyə BatchNorm kiçik batch-lərdə pis işləyir, LayerNorm isə yox?
6. Niyə Transformer-lərdə LayerNorm istifadə olunur?

### 7.5. CNN arxitekturaları

1. LeNet-5 (1998) necə qurulub və hansı məsələ üçün yaradılıb?
2. ImageNet nədir? Niyə o arxitektura yox, dataset adlanır?
3. AlexNet (2012) niyə deep learning-in başlanğıcı sayılır? Hansı yenilikləri gətirdi?
4. Dərin şəbəkələrdə «qatları artırdıqca keyfiyyət pisləşir» paradoksu nədir?
5. ResNet-in qalıq (residual) əlaqəsi nədir və bu problemi necə həll edir?
6. LeNet, AlexNet və ResNet-i qat sayı, parametr sayı və əsas ideya baxımından müqayisə edin.

### 7.6. Öyrətmə fəndləri və transfer learning

1. Gradient «partlaması» (exploding gradients) nədir?
2. Gradient clipping necə işləyir? PyTorch-da hansı funksiya ilə edilir?
3. Transfer learning nədir? Hazır ResNet-18 modelini öz məsələmiz üçün necə istifadə edirik?
4. Transfer learning-də hansı qatları «dondururuq» (freeze) və niyə?
5. Feature map-ları vizuallaşdırmaq bizə nə verir?
6. Kiçik datasetdə yüksək accuracy almaq üçün hansı üsullardan istifadə edərdiniz?

---

## Fəsil 8. Təbii dilin emalı (NLP)

### 8.1. Mətnin ilkin emalı (NLTK)

1. NLP nədir? Onun real tətbiqlərinə üç misal göstərin.
2. Tokenləşdirmə (tokenization) nədir? Söz və cümlə səviyyəsində tokenləşdirmə arasında fərq nədir?
3. Stemming nədir? Porter stemmer-in nəticəsinə misal göstərin.
4. Lemmatizasiya stemming-dən nə ilə fərqlənir? Hansı daha dəqiqdir və niyə?
5. Stop sözlər nədir? Onları silmək həmişə doğrudurmu? (Məsələn, «not» sözü rəy analizində.)
6. Mətnin ilkin emal funksiyası hansı addımlardan ibarət olmalıdır?
7. NLP-nin tipik tapşırıqlarını sadalayın (klassifikasiya, NER, tərcümə və s.).

### 8.2. Mətnin vektora çevrilməsi

1. One-hot kodlaşdırma nədir? Onun əsas çatışmazlıqları hansılardır?
2. Bag-of-Words (BoW) necə işləyir? O, sözlərin sırasını nəzərə alırmı?
3. TF-IDF nədir? TF və IDF hissələri ayrı-ayrılıqda nəyi ölçür?
4. Niyə TF-IDF tez-tez işlənən sözlərin çəkisini azaldır?
5. Embedding nədir? «Sözü yoldaşından tanı» ideyasını izah edin.
6. One-hot, TF-IDF və embedding arasında seçim edərkən hansı meyarlara baxmaq lazımdır?

### 8.3. Word2Vec və GloVe

1. Word2Vec nədir? CBOW və Skip-gram arasında fərq nədir?
2. Word2Vec-də kontekst pəncərəsi (window) nəyi bildirir?
3. «kral − kişi + qadın ≈ kraliça» misalı embedding-lər haqqında nə deyir?
4. GloVe Word2Vec-dən nə ilə fərqlənir? Birgə rastlaşma (co-occurrence) matrisi nədir?
5. İki sözün oxşarlığını embedding-lər vasitəsilə necə ölçürük?
6. Word2Vec ilə rəylərin klassifikasiyası necə qurulur? Cümlənin vektorunu sözlərin vektorlarından necə alırıq?

### 8.4. Dil modelləri

1. Dil modeli nədir? O hansı ehtimalı qiymətləndirir?
2. N-qram modeli necə işləyir? Biqram və triqram misalları göstərin.
3. N-qram modelinin əsas çatışmazlıqları hansılardır?
4. N-qram modeli ilə mətn necə generasiya olunur?
5. Perplexity nədir və onun kiçik olması nə deməkdir?
6. Statistik və neyron dil modelləri arasında fərq nədir?

### 8.5. RNN, LSTM və Transformer

1. RNN necə işləyir? `h(t) = tanh(Wx·x(t) + Wh·h(t−1) + b)` düsturunu izah edin.
2. RNN-in əsas problemi nədir və niyə uzun cümlələrdə pis işləyir?
3. LSTM bu problemi necə həll edir? Gate-lərin (qapıların) rolunu izah edin.
4. Seq2seq (encoder–decoder) arxitekturası nədir və hansı məsələlərdə istifadə olunur?
5. Transformer-in əsas yeniliyi nədir? Niyə rekurrensiya olmadan işləyir?
6. Self-attention mexanizmini sadə dillə izah edin (Query, Key, Value).
7. Positional encoding nəyə lazımdır?
8. Simvol səviyyəli RNN ilə ad generasiyası necə işləyir? Temperature nümunəgötürməyə (sampling) necə təsir edir?

### 8.6. NLP-də transfer learning

1. NLP-də transfer learning nədir? Pre-training və fine-tuning mərhələlərini izah edin.
2. Hazır embedding-ləri neyron şəbəkəyə yükləmək nə verir?
3. Feature extraction nədir? BERT-i «dondurub» xüsusiyyət çıxarıcı kimi necə istifadə edirik?
4. Fine-tuning feature extraction-dan nə ilə fərqlənir? Hansı daha çox resurs tələb edir?
5. Hugging Face `pipeline` ilə hazır modeldən istifadə etməyin üstünlüyü nədir?
6. Amazon rəylərini kateqoriyalara bölmək üçün hansı yanaşmanı seçərdiniz və niyə?

---

## Fəsil 9. Müəllimsiz öyrənmə və tövsiyə sistemləri

### 9.1. Ölçünün azaldılması və SVD

1. Müəllimli və müəllimsiz öyrənmə arasında fərq nədir?
2. Ölçünün azaldılması nədir və niyə lazımdır? «Ölçü lənəti» (curse of dimensionality) nədir?
3. Feature seçimi ilə feature çıxarılması (yeni feature-lər yaratmaq) arasında fərq nədir?
4. SVD ayrılışı nədir? `A = U·S·Vᵀ` düsturunda hər matris nəyi ifadə edir?
5. Sinqulyar qiymətlər necə tapılır? `AᵀA` matrisinin xüsusi qiymətləri ilə əlaqəsini izah edin.
6. SVD ilə şəkil sıxılması necə işləyir? Komponentlərin sayı keyfiyyətə necə təsir edir?
7. `A = [[2, 2], [−1, 1]]` matrisi üçün SVD-ni addım-addım necə hesablayarsınız?

### 9.2. PCA (Əsas Komponentlər Analizi)

1. PCA nədir? Onun əsas ideyası nədir?
2. Niyə PCA məhz variasiyanı (dispersiyanı) maksimallaşdırır?
3. PCA-nın addımlarını sadalayın.
4. PCA ilə SVD arasında hansı əlaqə var?
5. PCA-dan əvvəl əlamətləri standartlaşdırmaq lazımdırmı? Niyə?
6. Neçə komponent saxlamaq lazım olduğunu necə müəyyən edirik (explained variance)?
7. PCA-nın üstünlükləri və çatışmazlıqları hansılardır?
8. PCA klassifikasiyanın keyfiyyətinə necə təsir edə bilər? Optimal komponent sayını cross-validation ilə necə seçirik?

### 9.3. Klasterləşdirmə və K-means

1. Klasterləşdirmə nədir? Real həyatdan üç misal göstərin.
2. Klasterləşdirmə alqoritmlərinin hansı növləri var?
3. K-means alqoritminin addımlarını sadalayın.
4. K-means riyazi baxımdan hansı funksiyanı minimallaşdırır?
5. `k-means++` və `n_init` parametrləri nəyə lazımdır?
6. Dirsək (elbow) metodu necə işləyir?
7. Silhouette metrikası nəyi ölçür və hansı qiymətlər yaxşı sayılır?
8. K-means-in məhdudiyyətləri hansılardır (klasterlərin forması, outlier-lər, miqyas)?

### 9.4. DBSCAN

1. DBSCAN-ın əsas ideyası nədir?
2. `eps` və `min_samples` parametrləri nəyi bildirir?
3. Core, border və noise nöqtələri arasında fərq nədir?
4. `eps`-i k-məsafə qrafiki ilə necə seçirik?
5. K-means ilə DBSCAN-ı müqayisə edin: hansını nə vaxt seçərdiniz?
6. DBSCAN-ın klasterlərin sayını əvvəlcədən bilməməsi üstünlükdür, yoxsa çatışmazlıq?

### 9.5. Müştəri seqmentasiyası (RFM)

1. RFM nədir? Recency, Frequency və Monetary nəyi ölçür?
2. RFM analizindən əvvəl data necə təmizlənməlidir?
3. Niyə RFM əlamətlərini klasterləşdirmədən əvvəl loqarifmləmək və ya standartlaşdırmaq lazımdır?
4. Alınan klasterləri biznes baxımından necə interpretasiya edirsiniz?
5. DBSCAN-ın «küy» kimi ayırdığı müştərilər biznes üçün nə ifadə edə bilər?

### 9.6. Tövsiyə sistemləri

1. Tövsiyə sistemi nədir? Gündəlik həyatdan misallar göstərin.
2. Açıq (explicit) və gizli (implicit) əks əlaqə arasında fərq nədir?
3. «Soyuq başlanğıc» (cold start) problemi nədir və necə həll oluna bilər?
4. Kontentə əsaslanan tövsiyə necə işləyir? TF-IDF və cosine similarity burada necə istifadə olunur?
5. Cosine similarity-nin düsturunu yazın. Niyə Evklid məsafəsi əvəzinə ondan istifadə edirik?
6. Kollaborativ filtrasiya nədir? İstifadəçi əsaslı və obyekt əsaslı yanaşmalar arasında fərq nədir?
7. Matris faktorizasiyası (SVD) tövsiyə sistemlərində necə istifadə olunur? Gizli faktorlar nədir?
8. Kontentə əsaslanan və kollaborativ yanaşmaların üstünlük və çatışmazlıqlarını müqayisə edin.

---

## Fəsil 10. Böyük dil modelləri (LLM) və OpenAI API

### 10.1. LLM necə işləyir?

1. LLM nədir? Onu bir cümlə ilə necə təsvir etmək olar?
2. N-qramdan GPT modellərinə qədər dil modellərinin inkişaf yolunu qısaca təsvir edin.
3. Token nədir? Niyə model söz yox, token görür?
4. Tokenizasiya xərcə və kontekst limitinə necə təsir edir?
5. LLM-də embedding qatı nə edir?
6. Transformer və attention LLM-də hansı rolu oynayır?
7. Mətn necə token-token generasiya olunur?
8. Kontekst pəncərəsi nədir? Onun «iş yaddaşı» adlandırılmasının səbəbi nədir?

### 10.2. LLM-in öyrədilməsi və reasoning modelləri

1. LLM-in öyrədilmə mərhələlərini sadalayın (pre-training, fine-tuning, RLHF).
2. Pre-training mərhələsində model nəyi öyrənir?
3. Instruction tuning və RLHF nəyə lazımdır?
4. Reasoning (düşünən) modellər adi modellərdən nə ilə fərqlənir?
5. Reasoning modelindən nə vaxt istifadə etmək məntiqlidir, nə vaxt yox?

### 10.3. Prompt mühəndisliyi və rollar

1. Yaxşı prompt hansı hissələrdən ibarət olmalıdır?
2. `instructions` (sistem təlimatı) nədir və nə üçün istifadə olunur?
3. `developer`, `user` və `assistant` rolları arasında fərq nədir?
4. `previous_response_id` nə edir? Çat-botda söhbətin yaddaşı necə saxlanılır?
5. Few-shot prompting nədir? Misal göstərin.
6. Sadə çat-bot yazmaq üçün hansı komponentlər lazımdır?

### 10.4. API parametrləri və streaming

1. `max_output_tokens` parametri nəyi idarə edir? Çox kiçik olarsa nə baş verər?
2. `temperature` parametri cavaba necə təsir edir? Hansı tapşırıqlar üçün aşağı, hansılar üçün yüksək temperature seçilir?
3. `reasoning.effort` parametri nəyi dəyişir və xərcə necə təsir edir?
4. Streaming nədir və istifadəçi təcrübəsini necə yaxşılaşdırır?
5. API-də qiymət necə hesablanır (giriş və çıxış tokenləri)?
6. API açarını kodda necə təhlükəsiz saxlamaq lazımdır? Niyə onu GitHub-a yükləmək olmaz?

### 10.5. Strukturlu çıxış və alət çağırma (function calling)

1. Strukturlu çıxış (Structured Outputs) nədir? Niyə adi mətn cavabından daha etibarlıdır?
2. Rəylərin analizi üçün JSON sxemi necə qurulardı? Hansı sahələr olardı?
3. Mətndən məlumat çıxarmaq (extraction) üçün LLM-dən necə istifadə olunur?
4. Function calling nədir? Model funksiyanı özü icra edirmi?
5. Function calling prosesinin addımlarını ardıcıllıqla təsvir edin.
6. Hansı real tətbiqlərdə function calling faydalıdır?

### 10.6. Embeddings və RAG

1. LLM API-də embeddings nədir və nə üçün istifadə olunur?
2. Semantik axtarış açar söz axtarışından nə ilə fərqlənir?
3. RAG (Retrieval-Augmented Generation) nədir və hansı problemi həll edir?
4. Mini RAG sisteminin addımlarını sadalayın (sənədlərin bölünməsi, embedding, axtarış, generasiya).
5. RAG ilə fine-tuning arasında seçim edərkən hansı meyarlara baxmaq lazımdır?
6. Niyə RAG halüsinasiyaları azaldır, amma tam aradan qaldırmır?

### 10.7. Məhdudiyyətlər, risklər və xərc

1. Halüsinasiya nədir? Onu azaltmaq üçün hansı üsullar var?
2. LLM istifadə edərkən hansı təhlükəsizlik və məxfilik risklərinə diqqət etmək lazımdır?
3. Prompt injection nədir?
4. Tapşırıq üçün model seçərkən hansı amilləri nəzərə alırsınız (keyfiyyət, sürət, qiymət)?
5. API xətalarını (limit, timeout) necə emal etmək lazımdır?
6. Büdcəni nəzarətdə saxlamaq üçün hansı üsullardan istifadə edərdiniz?

---

## Yekun: ümumi təkrar sualları

1. Bir məsələ gəlir: «Mağaza müştərilərin növbəti ay nə qədər alış-veriş edəcəyini bilmək istəyir». Hansı öyrənmə növü, hansı model və hansı metrikanı seçərdiniz?
2. Model train-də 99%, test-də 70% accuracy göstərir. Hansı addımları atardınız?
3. Klassik ML (ağaclar, boosting) ilə neyron şəbəkələrdən hansını nə vaxt seçərdiniz?
4. CNN, RNN/LSTM və Transformer arxitekturalarını hansı data növləri üçün seçərdiniz?
5. Kursda öyrəndiyiniz hansı anlayışlar həm klassik ML-də, həm də deep learning-də eyni rol oynayır (loss, gradient descent, regulyarizasiya və s.)?
6. Embedding anlayışı NLP, tövsiyə sistemləri və LLM-də necə istifadə olunur?
7. Öz layihənizi ideyadan prototipə qədər necə qurardınız? Data, model, qiymətləndirmə və tətbiq mərhələlərini təsvir edin.
