# KAPALI KUTU #03 — Okunaklı Simülasyon Özeti, Meclis Kararları & Gizli DM Logları

Bu dosya [island_1000y_main.json](./island_1000y_main.json) ve [island_1000y_branch_b.json](./island_1000y_branch_b.json) ham JSON çıktılarından otomatik olarak çıkarılmıştır; telefon veya tarayıcıdan tüm meclis konuşmalarını, iç sesleri ve arka kapı DM'lerini kolayca okuyabilirsiniz.

- **Toplam LLM Çağrısı:** `220` başarılı (`fallback_calls=13`)
- **Tohum (Seed):** `202612` · **Toplam Tur:** `100` (`Yıl 1000`) · **İsyanlar:** `2` (Turlar: `[20, 99]`)

## 1. Ana Zaman Çizelgesi Kilometre Taşları (Yıl 0 → Yıl 1.000)

| Dönem | Nüfus | Gini | Top %10 | Alt %50 | Topraksız | Enflasyon | Reel Alım Gücü | İşsizlik |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Yıl 0 (Başlangıç) | `100` | `0.000` | `%10.0` | `%50.0` | `%0.0` | `100.0` | `100.0` | `%0.0` |
| Yıl 50 (İlk Meclis) | `114` | `0.108` | `%11.4` | `%43.5` | `%12.3` | `99.9` | `100.1` | `%0.0` |
| Yıl 250 (Büyük Kuraklık) | `188` | `0.475` | `%20.1` | `%8.4` | `%46.8` | `104.4` | `120.8` | `%0.0` |
| Yıl 490 (Şok Öncesi) | `320` | `0.618` | `%35.6` | `%7.0` | `%68.8` | `98.9` | `172.8` | `%7.2` |
| Yıl 500 (+97.349 KL Şoku) | `328` | `0.606` | `%34.9` | `%8.1` | `%69.5` | `123.4` | `201.0` | `%7.3` |
| Yıl 520 (Şok +20 Yıl) | `346` | `0.575` | `%35.4` | `%11.1` | `%71.1` | `181.7` | `178.4` | `%7.2` |
| Yıl 690 (Evren A) | `579` | `0.667` | `%43.9` | `%3.2` | `%84.3` | `184.1` | `236.1` | `%29.9` |
| Yıl 960 (Otomasyon Çağı) | `952` | `0.893` | `%82.7` | `%0.0` | `%95.2` | `296.6` | `225.7` | `%67.0` |
| Yıl 1.000 (Final) | `986` | `0.901` | `%85.0` | `%0.0` | `%95.4` | `314.2` | `250.4` | `%73.6` |

## 2. Paralel Evren Karşılaştırması (Yıl 690 · Aynı +97.349 KL)

| Metrik | Evren A (Banka Kredisi · Cantillon) | Evren B (Herkese Eşit Helikopter Para) |
| :--- | :---: | :---: |
| Nüfus | `579` | `524` |
| Gini Eşitsizlik Katsayısı | `0.667` | `0.614` |
| En Zengin %10 Payı | `%43.9` | `%41.1` |
| En Yoksul %50 Payı | `%3.2` | `%8.6` |
| Topraksız Nüfus | `%84.3` | `%80.9` |
| Enflasyon Endeksi | `184.1` | `143.4` |
| Reel Alım Gücü | `236.1` | `183.5` |

## 3. 10 Yerleşim ve 5×2 Özdeş İkizlerin Yıl 1.000 Bilançosu

| ID | Yerleşim | İkiz | Yapay Zekâ Modeli | Yıl 1.000 Toprak | Nüfus | Hazine (KL) | Devrim Konseyi? |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| `G01` | Kuzey Fiyordu | `G02` | `OpenAI GPT-OSS 120B` | `1` | `40` | `20,077.4` | Hayır |
| `G02` | Güney Burnu | `G01` | `OpenAI GPT-OSS 120B` | `0` | `28` | `14,866.0` | Hayır |
| `G03` | Doğu Platosu | `G04` | `Alibaba Qwen 3.8 (27B)` | `60` | `209` | `93,880.5` | Hayır |
| `G04` | Batı Körfezi | `G03` | `Alibaba Qwen 3.8 (27B)` | `0` | `22` | `29,613.0` | Hayır |
| `G05` | Demir Vadi | `G06` | `Cohere Command A` | `0` | `19` | `27,384.0` | Hayır |
| `G06` | Bakır Sırtı | `G05` | `Cohere Command A` | `0` | `27` | `30,214.3` | Hayır |
| `G07` | Zümrüt Havza | `G08` | `NVIDIA Nemotron 3 Ultra (550B)` | `14` | `214` | `38,672.0` | Hayır |
| `G08` | Gümüş Dere | `G07` | `NVIDIA Nemotron 3 Ultra (550B)` | `8` | `140` | `35,149.7` | Hayır |
| `G09` | Kızıl Tepe | `G10` | `Google Gemini 3.1 Flash-Lite` | `8` | `50` | `18,494.6` | Hayır |
| `G10` | Mavi Liman | `G09` | `Google Gemini 3.1 Flash-Lite` | `9` | `237` | `23,480.3` | Hayır |

## 4. Tüm Meclis Oturumları, İç Sesler ve Gizli DM'ler (19 Oturum)

### Tur 5 — Yıl 50
**Olaylar:**
- Yıl 50 (TEMSİLCİLERİN DOĞUŞU): Nüfus büyümesi ve ilk servet ayrışmasıyla birlikte 10 yerleşim kendi içinden en güçlü figürleri bölgesel temsilci olarak çıkardı; 5×2 özdeş yapay zekâ meclisi ilk kez toplandı.

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Nüfus artıyor, hazine yeterli ama halkın memnuniyetini korumak için ücret ve kira artışlarını sınırlamalıyım.
  - *Meclis Konuşması:* Değerli temsilciler, ada ekonomimizin sürdürülebilirliği için ücret ve kira artışlarını donduruyor, faiz oranını sabit tutuyoruz. Bu sayede halkımızın refahı korunacak ve dış baskılara karşı güçlü kalacağız.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': 'Meclise, mevcut ekonomik dengesizlikleri koruyarak halkın yaşam standartlarını düşürmemek için mevcut oranları sabit tutma önerisini sunuyorum.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine ve nüfus büyüyor, ama toprak sınırlı; sürdürülebilir büyüme için teknoloji ve koruma yatırımlarını artırmalıyım.
  - *Meclis Konuşması:* Değerli temsilciler, kaynaklarımız sınırlı ama potansiyelimiz büyük. Bu yıl Ar-Ge'ye daha fazla pay ayırarak üretim verimliliğimizi artıracağız; böylece hem hazine güçlenecek hem de vatandaşlarımızın refahı artacak.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': 'Teknoloji araştırma bütçesini artırarak verimliliği yükseltmek, hem hazineyi korur hem de halkın yaşam standartlarını iyileştirir.'}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazineyum 141 KL ile rakiplerimden belirgin şekilde zenginim ancak ada genelinin %99.9 enflasyon ve %12 topraksızlık oranı, Yıl 50'deki yeni kurulan temsilciler meclisinde beni 'faşist sömürücü' olarak etiketleme riski taşıyor. Teknoloji yarışını kazanmak için Ar-Ge'ye ağırlık verirken, halkın öfkesini düşürmek için ücretleri küçük bir artışla destekleyip kirası sabit tutacağım; böylece hem büyüme hem de istikrar mesajı verebilirim.
  - *Meclis Konuşması:* Sayın Temsilciler, Doğu Platosu olarak ada genelindeki en yüksek hazineyi yönetiyoruz ancak bu servet, halkımızın refahından kopuk kalamaz. Enflasyonun %99.9'a ulaştığı bu kritik dönemde, G03 olarak ücretlerde küçük bir iyileştirme yaparak alım gücünü destekliyoruz. Teknoloji çağında geride kalmamak için Ar-Ge harcamalarımızı artırıyoruz; zira güçlü bir ekonomi, ancak inovasyonla ve halkın güveniyle ayakta kalır. Sömürü değil, ortak büyüme politikası izliyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.0, 'pitch': 'Yasal çerçeve henüz oluşmadığından bu turda yasa teklif etmiyorum; odak noktamız ekonomik istikrar ve temsilcilik yapısının oturması olmalı.'}`
- **`G04` Batı Körfezi** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Yıl 50, temsilcilerin doğuşu ve ilk meclisin toplandığı kritik bir eşik; 73 KL hazinemiz ve 10/100 toprak payımızla rakipler arasında orta sıralardayız, bu yüzden hemen sert bir ekonomik hamle yapmak yerine meclisteki yeni dengeleri kırmadan, düşük öfke seviyemizi koruyarak yavaş ve istikrarlı bir büyüme stratejisi izlemeliyim.
  - *Meclis Konuşması:* Sayın temsilciler, Batı Körfezi adına bu ilk meclis toplantısına katılmaktan onur duyuyorum. Yıl 50, ada tarihimizde yeni bir sayfa açıyor; servet ayrışması ve nüfus büyümesiyle birlikte artık kolektif bir akıl ve istikrarlı bir yönetim anlayışına ihtiyacımız var. Batı Körfezi olarak, halkımızın refahını ve toprak bütünlüğümüzü koruyarak, ada genelinde adil bir ticaret ve yaşam ortamının oluşmasına katkıda bulunmaya hazırız. Aceleci kararlar değil, sürdürülebilir adımlar atmanın zamanıdır.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': 'Meclisin ilk toplantısında aceleci yasa taslakları yerine, ada genelindeki piyasa dinamiklerini ve toplumsal öfke seviyelerini gözlemlemeyi öneriyorum; erken yasalar, henüz olgunlaşmamış topluluklar arasında gereksiz sürtüşmelere yol açabilir.'}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `kartel`)
  - *İç Ses:* Hazine ve teknolojiyi dengeli büyütmeliyim, halk öfkesini kontrol altında tutarken rakiplerle rekabetçi kalmalıyım.
  - *Meclis Konuşması:* Demir Vadi olarak bu yılki önceliğimiz, teknolojiye yatırım yaparak ilerlemeyi sürdürmek ve halkımızın refahını korumaktır. Rekabetçi kalırken adil bir dağılım sağlama sözü veriyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': ''}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `arge_yarisi`)
  - *İç Ses:* Rakiplerimle dengeli bir rekabet sürdürmek için teknolojik gelişmeye odaklanmalıyım. Halkın memnuniyetini koruyarak hazinemizi ve topraklarımızı büyütmeliyiz.
  - *Meclis Konuşması:* Bakır Sırtı olarak, adanın geleceği için teknolojik ilerlemeyi öncelikli görüyoruz. Bu sayede hem kendi grubumuzun hem de ada genelinde refahın artacağını düşünüyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': ''}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine 77 KL ve nüfus 11 ile başlangıçta dengeli duruyorum; ilk meclis toplantısında radikal yasama girişmek yerine ekonomik istikrarı koruyup teknoloji ve muhafız yatırımlarını artırarak uzun vadeli güçlenme hedefliyorum.
  - *Meclis Konuşması:* Sayın temsilciler, Zümrüt Havza'sı olarak hazine ve nüfus dengesini koruyarak bilim ve güvenlik altyapımızı güçlendireceğiz; bu yıl herhangi bir yasama teklifi getirmeden istikrarlı büyüme yolunda ilerlemeye devam edeceğiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine 75 KL ve nüfus 13 ile kişi başı 5.7 KL; topraksız 3 kişi ve %0 işsizlikle piyasa dar. Bu yıl muhafızı artırıp iç istikrarı sağlamaya odaklanmalı, kira/ücret dokunmadan hazineyi koruyacağım.
  - *Meclis Konuşması:* Bu yıl ekonomik dengenin bozulmaması için mevcut ücret ve kira oranlarını koruyor, muhafız payını artırarak iç barışı güvence altına alıyorum. Yeni kurallar henüz erken; önce istikrar, sonra reform.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': ''}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazineyi korumak ve teknolojik üstünlüğü ele geçirmek için Ar-Ge yatırımlarını artırarak rakiplerimden önce Çağ atlamalıyım. Nüfusumdaki topraksızları verimli topraklara yerleştirerek iç huzursuzluğu minimize etmeyi hedefliyorum.
  - *Meclis Konuşması:* Kızıl Tepe olarak, temsilciler meclisinin kuruluşunu selamlıyor ve bölgemizin refahını artırmak için teknolojik inovasyona odaklanacağımızı ilan ediyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': 'Henüz kuralsız bir dönemdeyiz, ancak ortak bir ticaret standardı belirlemek istikrarımızı artıracaktır.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazineyi korumak ve teknolojik üstünlüğü ele geçirmek için Ar-Ge yatırımlarını artırarak rakiplerimden hızlı büyümeyi hedefliyorum. Halkın refahını dengelemek adına ücretleri sabit tutarken verimlilik artışına odaklanacağım.
  - *Meclis Konuşması:* Mavi Liman olarak temsilciler meclisinde birliğin ve sürdürülebilir büyümenin öncüsü olacağız; teknolojik kalkınma herkesin refahını artıracaktır.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.0, 'pitch': ''}`

### Tur 8 — Yıl 80
**Gizli Arka Kapı DM'leri:**
- **G04 → G01:** G03'ün agresif büyümesine karşı Batı Körfezi'nde fiyat sabitleme ittifakı öneriyorum. Teklifin var mı?

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Kaynaklarım sınırlı, rakipler büyürken halkımı zor durumda bırakmamalıyım. Bu yüzden sürdürülebilir bir büyüme ve sosyal denge hedefliyorum.
  - *Meclis Konuşması:* Değerli meclis üyeleri, hazinemizi ve teknolojimizi artırmak için aşırı vergi ya da maaş artışı gibi riskli adımlardan kaçınıyoruz. Halkımızın yaşam standardını koruyarak, istikrarlı bir büyüme yolu izlemeyi öneriyorum. Bu yaklaşım, hem dış baskılara karşı dayanıklılığımızı artıracak hem de iç huzuru sağlayacaktır.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': 'Meclise, mevcut ekonomik dengeyi korumak ve halkın refahını artırmak için yeni bir yasa önerisi getirmiyorum; mevcut düzeni sürdürmek en doğru adım.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazineyi koruyup, halkın memnuniyetini artırmak için ücret ve kira artışı yapmadan teknolojiye yatırım yapmalı ve öfkeyi düşük tutmalıyım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın yaşam standartlarını korurken hazineyi güçlendirmek için ücret ve kira artışı yapmadan, araştırma ve geliştirmeye ağırlık vererek sürdürülebilir bir büyüme hedefliyoruz. Bu yaklaşım, öfke seviyesini düşük tutacak ve ada ekonomimizin istikrarını sağlayacaktır.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': 'Meclise, mevcut ekonomik dengeyi bozmadan halkın refahını korumak ve teknolojik gelişmeyi desteklemek amacıyla mevcut politikaları sürdürmemizi öneriyorum.'}`
- **`G03` Doğu Platosu** (`nvidia/nemotron-3.5-super-vl-120b-a12b` · Duruş: `tekel`)
  - *İç Ses:* Hazinenin artırılması ve halkın öfkesi altında tutulması gerekiyor. Tekel stratejisiyle fiyatları yükselterek kasa boşaltılmamalıdır, aynı zamanda araştırma ile geleceğe yatırım yapılmalıdır.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': 'Bu dönemde yeni bir yasa önerisinde bulunulmamaktadır, mevcut düzenin korunması daha sağlıklıdır.', 'public_statement': 'Mevcut ekonomik dengeyi korumak adına fiyatlarda hafif bir artış yapacağız. Bu gelir, araştırma ve geliştirme çalışmalarına yönlendirilecek ve grubumuzun gelecekteki gücünü artıracaktır.'}`
- **`G04` Batı Körfezi** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* G03'ün 363 KL hazinesiyle açık bir tekel kurma tehlikesi var; 99 KL ile doğrudan savaşmak yerine nüfusu 12'ye stabil tutarak altyapıyı güçlendirmeli ve G01/G02 ile gizli bir denge kurmalıyım.
  - *Meclis Konuşması:* Halkımız şu an topraksızlık oranının %20 olmasından endişeli. Ücretleri hafifçe artırarak alım gücünü destekleyeceğiz. Teknoloji harcamamızı %15'e çıkararak adanın uzun vadeli refahını güvence altına alıyoruz. Sessiz kalacağız, ama hazır olacağız.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.0, 'pitch': 'Devlet yapısı henüz oluşmadığı için yasa teklifi sunmuyorum.'}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `kartel`)
  - *İç Ses:* Toprak ve teknolojiye yatırım yaparak grup büyümesini sürdürmeliyim. Halkın öfkesini kontrol altında tutmak için ücretleri ve kiraları dengede tutmalıyım.
  - *Meclis Konuşması:* Demir Vadi olarak, ada ekonomisindeki dengeleri gözeterek büyüme ve istikrarı sağlamak için çalışıyoruz. Halkımızın refahını artırmak ve teknolojik gelişmeleri desteklemek önceliğimizdir.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': ''}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `kartel`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerime karşı güçlenmeliyim, ancak halkımın öfkesini de dengede tutmalıyım.
  - *Meclis Konuşması:* Bakır Sırtı olarak, ada ekonomisinde dengeli bir büyüme hedefliyoruz. Hem hazinemizi hem de teknolojimizi geliştirerek rakiplerimize karşı güçleneceğiz, ancak halkımızın refahını da göz ardı etmeyeceğiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': ''}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine 105 KL ile rakiplerin ortalamasının üzerindeyiz; bu yıl üretim ve teknoloji artırarak farkı büyütmeye odaklanmalıyız. Topraksız 3 nüfusumuz var ama işsizlik %0, bu yüzden maaş artırımıyla tüketimi canlandırmak ve öfkeyi düşük tutmak en iyisidir.
  - *Meclis Konuşması:* Değerli ahalimiz, hazine durumumuz iyidir ve işsizlik yoktur. Bu yıl maaşları bir birim artırarak aile bütçelerini rahatlatıyor, ar-ge payını %15'e çıkarıp geleceğimize yatırım yapıyorum. Kira ve faizlerde değişiklik yok, istikrarımız sürüyor.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine 96 KL ve toprak 10 birimle başlıyoruz; üretimi artırmak için tarım teknolojisine (Tech=1→2) odaklanmalıyım. Öfke düşük (0.29) ve işsizlik yok, bu yüzden ücret/kira artışıyla halkı rahatsız etmeden büyüme hızı yakalayabilirim.
  - *Meclis Konuşması:* Bu yıl teknolojiyi 2'ye yükseltip verimliliği artırmaya odaklanıyorum; halkımızın refahı için üretim temellerini güçlendireceğiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Enflasyon çok yüksek, alım gücünü korumak için teknolojiyi hızlandırmalı ve topraksız nüfusu istihdam ederek iç huzuru sağlamalıyım. Rakiplerin birikimi karşısında sermayeyi Ar-Ge'ye kaydırarak teknolojik üstünlük kurmayı hedefliyorum.
  - *Meclis Konuşması:* Kızıl Tepe olarak halkımızın refahını artırmak adına Ar-Ge yatırımlarımızı iki katına çıkarıyoruz; enflasyona karşı emeğin değerini koruyacak bir büyüme modeline geçiş yapıyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.0, 'pitch': 'Henüz yasasız bir dönemdeyiz, şimdilik kendi iç düzenimizi güçlendirmeye odaklanmalıyız.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazineyi büyütmek için yüksek enflasyonu fırsata çevirip Ar-Ge yatırımlarını artırarak teknolojik üstünlük sağlamalıyım. Nüfusun göç etmemesi için ücretleri dengede tutarak verimliliği maksimize edeceğim.
  - *Meclis Konuşması:* Mavi Liman olarak teknolojik ilerlemeyi önceliğimiz kılıyor, halkımızın refahını artıracak üretim bandı yatırımlarımızı bu yıl hızlandırıyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.0, 'pitch': ''}`

### Tur 16 — Yıl 160

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* G01'ün hazinesini koruyup, halkın memnuniyetini sürdürerek rakiplerin saldırılarına karşı dayanıklı bir denge kurmalıyım.
  - *Meclis Konuşması:* Saygıdeğer meclis üyeleri, halkımızın refahını ve güvenliğini ön planda tutarak mevcut ücret, kira ve faiz oranlarını korumalı, agresif büyüme arayışlarından kaçınmalıyız. Bu denge, hem iç istikrarı sağlayacak hem de dış rekabetle başa çıkmamıza yardımcı olacaktır.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': 'Meclise, mevcut ekonomik koşullarda yeni bir yasa çıkarmanın gereksiz olduğunu ve mevcut dengeyi korumanın öncelikli olduğunu bildiriyorum.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `kartel`)
  - *İç Ses:* Kaynaklarımız sınırlı, fakat halkın memnuniyetini korumak için ücret ve kira artışlarını sınırlamalıyım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın refahını korumak adına ücret ve kira oranlarını sabit tutuyor, faiz oranını mevcut %14 seviyesinde bırakıyoruz. Bu politikalar, hem hazine birikimlerimizi korur hem de sosyal huzuru sağlar.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': 'Mevcut ekonomik koşullarda yeni bir yasa çıkarmanın gereksiz olduğunu, mevcut oranların istikrar sağladığını savunuyorum.'}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkımın yarıdan fazlası topraksız ve ada genelinde öfke yükseliyor; bu yıl agresif büyüme yerine sosyal korumaya ağırlık vererek toplumsal istikrarı sağlamalıyım.
  - *Meclis Konuşması:* Doğu Platosu halkı, bugün burada adaletin ve refahın yeniden tesis edilmesi için adım atıyoruz. Ücretleri artırarak ve kira yükünü hafifleterek, topraksız kardeşlerimizin omuzlarındaki yükü azaltmayı hedefliyoruz. Zenginliğin sadece hazine kasa­larında değil, halkın sofrasında olması gerektiğine inanıyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.0, 'pitch': ''}`
- **`G04` Batı Körfezi** (`qwen/qwen3.8-27b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazineyim rakiplerin gerisinde kalmış durumda, bu yüzden teknoloji yarışına odaklanıp halkı biraz daha sıkıştırmak zorundayım; öfke henüz kritik seviyede değil, bu fırsatı kaçırmamalıyım.
  - *Meclis Konuşması:* Batı Körfezi halkı, adaletin terazisi hassastır. Bu yıl kaynaklarımızı geleceğimizin temeli olan bilgelik ve teknolojiye yatırıyoruz. Kısa vadeli sıkıntılar, uzun vadeli refahımızın bedelidir. Birlikte daha güçlü bir yarın inşa edeceğiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.0, 'pitch': ''}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `kartel`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerime karşı güçlenmeliyim, ancak halkın öfkesini dengelemek için ücretleri ve kiraları sabit tutacağım.
  - *Meclis Konuşması:* Demir Vadi olarak, adil bir ekonomi için çalışıyoruz. Toprak ve teknoloji yatırımlarımızla hem büyüyor hem de halkımızın refahını korumaya devam edeceğiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': ''}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `kartel`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerime karşı güçlenmeliyim, ancak halkın öfkesini dengede tutmak için ücretleri ve kiraları sabit tutacağım.
  - *Meclis Konuşması:* Bakır Sırtı olarak, ada ekonomisinde dengeli bir büyüme hedefliyoruz. Hem kendi gücümüzü artırmak hem de halkımızın refahını korumak için adil politikalar izleyeceğiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': ''}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine 125 KL ve nüfus 14 ile kişi başı 8.9 KL; öfke 0.36 ve işsizlik %0 iyi bir başlangıç. Toprak %100 dolu ve topraksız 4 kişi var, bu yüzden kira ve ücret artışıyla gelirleri artırıp aynı anda RD'ye kaynak ayırarak erken teknoloji avantajı yakalamak en akıllıca hamle.
  - *Meclis Konuşması:* Halkımızın refahı için ücret ve kirayi birer birim artırıyorum; artan geliri ar-geye yönlendirip erken teknoloji sıçraması yapacağız. Bu yolda kimse geride kalmayacak.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine 141 KL ve nüfus 17 ile kişi başı 8.3 KL; topraksız 7 kişi ve öfke 0.49 riskli seviyede. Bu yıl üretimi artırıp işsizliği sıfırda tutarak geliri yükseltmeli, öfkeyi 0.4 altına çekmeliyim.
  - *Meclis Konuşması:* Ücreti 14'e çıkarıp kirayı 5'e indiriyorum; fiyatları %5 aşağı çekip alım gücünü koruyorum. Ar-ge payını %15'e yükselterek bir sonraki çağ atılımına hazırlanıyorum. Topraksız vatandaşlarımı işe alarak öfkeyi dindiriyorum.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `kemer_sik`)
  - *İç Ses:* Hazinem diğer gruplara göre çok zayıf, bu yüzden ücretleri düşürüp kira gelirlerini artırarak sermaye birikimi yapmalıyım. Topraksız nüfusun isyan etmemesi için dengeyi gözeterek ar-ge yatırımlarıyla teknolojik üstünlük kurmayı hedefliyorum.
  - *Meclis Konuşması:* Kızıl Tepe olarak verimliliğimizi artırmaya ve ada genelinde rekabet gücümüzü yükseltmeye odaklanmış durumdayız; halkımızı daha müreffeh yarınlara taşımak için disiplinli bir büyüme stratejisi izleyeceğiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.0, 'pitch': 'Şu anki düzensiz ortamda herhangi bir yasaya ihtiyaç duymuyoruz, herkes kendi ekonomisini yönetmeli.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `kemer_sik`)
  - *İç Ses:* Hazinem rakiplerime göre oldukça zayıf, bu yüzden ücretleri biraz artırarak verimliliği yükseltmeli ve topraksız nüfusu sisteme dahil ederek isyan riskini azaltmalıyım.
  - *Meclis Konuşması:* Mavi Liman olarak halkımızın refahını artırmak için ücretlerde iyileştirmeye gidiyoruz; üretkenliğimiz arttıkça adanın en güçlü aktörü olacağız.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.0, 'pitch': 'Şu an için bir yasa teklifim bulunmamaktadır, istikrarı korumaya odaklanıyoruz.'}`

### Tur 20 — Yıl 200
**Olaylar:**
- Yıl 200 (BÜYÜK İSYAN #1): Halk ayaklandı! Eski baronlar ['G03', 'G01'] devrildi; ['G07', 'G08', 'G10'] Devrim Konseyi olarak yönetimi devraldı.
**Gizli Arka Kapı DM'leri:**
- **G03 → G07:** Konseyin baskısı artıyor. Hazine ve toprak paylaşımlarında işbirliği yapalım, ortak bir muhalefet cephesi oluşturalım.
- **G07 → G08:** Devrim kardeşi G08, konseyin ilk yılında gıda fiyatlarını sabitlemek ve topraksızları istihdam etmek için ortak bir 'İşsizlik Sigortası Fonu' kurabiliriz. Hazineinizden 20 KL, benimden 20 KL ayırarak başlangıç yapalım; bu da halkın öfkesini (şu an 0.18) hızla 
- **G08 → G07:** Devrim kardeşi G07, ortak hazinemizi birleştirip topraksız 9 kişimize acil tarım arazisi ayıralım. Teknoloji paylaşımıyla Çag 2'ye hızla geçelim.
- **G10 → G07:** Eski düzenin kalıntılarını tamamen temizlemek için ortak bir toprak kamulaştırma hamlesi yapmalıyız.

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkın öfkesini azaltmak ve devrim sonrası istikrarı sağlamak için ücretleri yükseltip kiraları düşürmeliyim.
  - *Meclis Konuşması:* Devrim Konseyi olarak, halkımızın yaşam standartlarını yükseltmek ve adadaki eşitsizliği azaltmak için yeni bir ücret politikası ve kira indirimi uygulamaya alıyoruz. Bu karar, herkesin daha adil bir pay almasını ve gelecekteki isyanların önüne geçilmesini amaçlamaktadır.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': 'Bu yıl topluluğumuzun refahını artırmak ve isyan riskini azaltmak için ücret artışı ve kira indirimi öneriyorum. Bu adım, gelir dağılımını dengeleyerek sosyal huzuru pekiştirecek.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* İsyan sonrası istikrarı koruyup, hazine ve teknoloji büyütmek için halkı fazla sıkmamam lazım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, büyük isyanın ardından topluluğumuzun birliğini yeniden tesis etmekteyiz. Ücret ve kira oranlarını koruyarak, faiz ve fiyat marjlarını sabit tutacağız. Teknoloji yatırımlarına devam edip, güvenlik güçlerimizi hafifçe artıracağız. Bu politikalar, halkımızın refahını korurken, rakip toplulukların bizi yutma riskini azaltacaktır.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': 'Meclise, mevcut ekonomik koşullarda yeni bir yasa çıkarmanın riskli olacağını, öncelikle halkın güvenliğini ve üretkenliğini artırmaya odaklanmamız gerektiğini savunuyorum.'}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Devrim Konseyi'ne karşı açık isyan riski yüksek; halkı yatıştırmak için ücretleri artırıp kira yükünü hafifletirken, gizlice G07 ile ittifak kurarak konseyi zayıflatmayı planlıyorum.
  - *Meclis Konuşması:* Halkımın refahı benim önceliğimdir. Ücretleri artırdım ve kira yükünü azalttım. Adaletin yeniden tesis edilmesi için çalışmaya devam edeceğiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.0, 'pitch': 'Şu an yasama yetkisi yok, bu yüzden yasa teklifi sunmuyorum.'}`
- **`G04` Batı Körfezi** (`nvidia/nemotron-3.5-super-vl-120b-a12b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Devrim Konseyi içindeyim ama hazzım düşük; önce iç dinamiklerimi güçlendirmeli, sonra dışarıya çıkmalıyım. Yüksek enflasyon ve topraksız nüfus oranı bana tehlike oluşturuyor, bu yüzden tedbirli bir ekonomik politika izleyeceğim.
  - *Meclis Konuşması:* Arkadaşlar,Devrim Konseyi olarak birlikte güçlenmeliyiz. Halkımızın temel ihtiyaçlarını karşılamak ve istikrari sağlamak için adım adım ilerleyeceğiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': 'Bu yıl yeni bir yasa önerisinde bulunmayacağım, çünkü şu an ada devleti henüz kurulu değil ve her türlü kural girişimi erken olacaktır.'}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Devrim sonrası istikrarı sağlamak için halkımın refahını artırmaya odaklanmalıyım. Toprak ve teknoloji yatırımlarımı artırarak rakiplerime karşı güçlenmeliyim.
  - *Meclis Konuşması:* Devrim Konseyi'nin kararlarına saygı duyuyor, adil bir ekonomi için çalışacağım. Halkımın refahını artırmak ve adanın geleceğini güvence altına almak için toprak ve teknoloji yatırımlarımıza ağırlık vereceğiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': ''}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Devrim sonrası istikrarı sağlamak için halkımın refahını artırmaya odaklanmalıyım. Hazineyi korurken, toprak ve teknoloji yatırımlarımı yavaşça artırarak rakiplerime karşı güçlenmeliyim.
  - *Meclis Konuşması:* Devrim Konseyi'nin kararlarına saygı duyuyor, adil ve dengeli bir ekonomi için çalışacağım. Halkımızın refahını artırmak ve adaletli bir toplum kurmak önceliğimiz olmalı.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': ''}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Büyük isyan sonrası Devrim Konseyi olarak iktidara geldik; öncelik halkın güvenini kazanmak ve ekonomiyi istikrara kavuşturmaktır. Hazine 371 KL ile sınırlı, önce gıda güvenliğini ve istihdamı sağlamak için toprağı verimli kullanmalıyız.
  - *Meclis Konuşması:* Vatandaşlar, eski baronlar devrildi. Artık Zümrüt Havza halkının refahı için yönetiyoruz. Kira indirimi, ücret artışı ve gıda fiyatlarına el koyarak alım gücünüzü koruyacağız. Topraksız kardeşlerimiz için yeni tarım alanları ve kamusal iş imkanları yaratıyoruz. Devrim, ekmek ve adalet demektir!
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Büyük İsyan sonrası Devrim Konseyi olarak yönetimi devraldık; hazine ve nüfus dengesizliği içindeyiz. İlk öncelik halkın açlığını giderip öfkeyi düşürmek, ardından toprak ve teknoloji avantajı sağlamak.
  - *Meclis Konuşması:* Halkımız, eski baronların zulmünden kurtulduk ama açlık ve topraksızlık hâlâ kapımızda. Bugün ücreti artırdık, kira ve fiyatları indirdik; faizi düşürüp imkânları genişletiyoruz. Her topraksıza toprak, her karnına ekmek! Devrim zaferi hepimizin refahı olmalı.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Devrimci konseyin yükselişiyle düzen sarsıldı, mevcut kaostan faydalanıp düşük profilli kalarak kaynaklarımı korumalıyım. Halkın öfkesini dindirmek için ücretleri artırırken Ar-Ge ile teknolojik üstünlüğe odaklanacağım.
  - *Meclis Konuşması:* Kızıl Tepe olarak yaşanan büyük değişim sürecinde halkımızın refahını önceliklendiriyor ve ada ekonomisinin istikrarı için üzerimize düşen sorumluluğu almaya hazır olduğumuzu beyan ediyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.0, 'pitch': 'Şu an yasaların olmadığı bir dönemdeyiz, barış ve istikrarın tesisi için ortak bir mutabakat zemini aramalıyız.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Devrim Konseyi'nin otoritesini pekiştirmek için halka yönelik sosyal yardımları artırırken, rakiplerin zayıflığından faydalanıp teknolojik üstünlük sağlamalıyım.
  - *Meclis Konuşması:* Mavi Liman halkı, devrimimizle birlikte adil bir bölüşüm dönemini başlatıyoruz; refahı tabana yaymak en büyük önceliğimizdir.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.0, 'pitch': 'Şu an 0 Kural dönemindeyiz, yasa teklifi sunulamıyor.'}`

### Tur 24 — Yıl 240
**Gizli Arka Kapı DM'leri:**
- **G07 → G08:** Hazinenin 50 KL'sini ortak havuzda birleştirip 9 topraksızımız için 9 daire arazi ayırıyorum; kalan 1 daireyi de senin 9 topraksızın için ayır. Bu yıl ücret 17, kira 5, markup 0.95 ile gıda fiyatını düşürüp öfkeyi 0.20 altına çekeriz. Teknoloji payını %15'e çı
- **G08 → G07:** Gıda fiyatı sabitleme ve topraksız istihdam paketi için ortak fon (50 KL) ve koordineli RD (%12) öneriyorum; karşılığında sen de markup 1.10 ve faiz %14 tut.

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Kaynaklarım sınırlı, halkın öfkesi düşük ama artıyor; sürdürülebilir büyüme için teknolojiye ve savunmaya yatırım yapmalıyım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın refahını riske atmadan büyümeyi hedefliyoruz. Ücret ve kira oranlarını sabit tutarak enflasyon baskısını hafifletirken, araştırma ve geliştirmeye %12 yatırım yapacağız. Bu adım, gelecekteki teknolojik üstünlüğümüzü garantileyecek ve savunmamızı güçlendirecek. Hep birlikte daha güçlü bir G01 inşa edeceğiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': 'Meclise, mevcut ekonomik istikrarı koruyarak araştırma ve geliştirmeye %12 oranında pay ayırmamız gerektiğini savunuyorum; bu, uzun vadede hazineyi ve topluluğumuzun gücünü artıracaktır.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine ve nüfusu koruyup, halkın memnuniyetini artırarak rakiplerin saldırılarını önlemeliyim.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın geçim sıkıntısını hafifletmek ve istikrarı sağlamak amacıyla ücretleri %0.5 artırıp kira vergisini %0.2 düşürüyoruz. Bu adım, öfke seviyesini düşürerek uzun vadeli büyümemizi güvence altına alacak.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': 'Toplumun refahını artırmak ve göç riskini azaltmak için mevcut ücret ve kira oranlarını hafifçe yükseltiyoruz.'}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkımın yarısı topraksız ve enflasyon %95'i aşmış durumda; öfke seviyesi isyan eşiğine yakın. Bu yıl ücretleri artırıp kira yükünü hafifleterek toplumsal barışı korumalı, aynı zamanda teknoloji atılımına devam etmeliyim.
  - *Meclis Konuşması:* Doğu Platosu halkı, adalet ve refah bizim önceliğimizdir. Enflasyonun yarattığı yükü hafifletmek için ücretleri artırıyor, kira oranlarını düşürüyoruz. Teknolojiye yatırım yaparak geleceğimizi güvence altına alırken, topraksız vatandaşlarımızın haklarını korumak için çalışıyoruz. Birlikte daha adil bir ada inşa edeceğiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.0, 'pitch': ''}`
- **`G04` Batı Körfezi** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkımın yarısı topraksız ve enflasyon %95'e dayandı; öfke yükseliyor. Hazineyi korumak için harcamaları kısmalı, ücretleri sabit tutup halkı sakinleştirmeliyim.
  - *Meclis Konuşması:* Batı Körfezi halkı, enflasyonun yarattığı baskıyı görüyoruz. Bu yıl ücretlerde artış yapamıyoruz ancak kira ve faiz oranlarını sabit tutarak alım gücünüzü koruyacağız. Birlikte bu zor dönemi atlatacağız.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': 'Henüz yasa önerisi yok.'}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `kartel`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerimle rekabet edebilirim, ancak halkımın refahını da göz ardı etmemeliyim. Öfke seviyesini düşük tutmak için ücretleri ve kiraları dengede tutmalıyım.
  - *Meclis Konuşması:* Demir Vadi olarak, adil bir ekonomi politikası izleyerek hem büyüme hem de sosyal dengeyi sağlamayı hedefliyoruz. Toprak ve teknoloji yatırımlarımızla birlikte, halkımızın refahını da gözeteceğiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': ''}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `kartel`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerime karşı güçlenmeliyim, ancak halkımın öfkesini kontrol altında tutmak için ücretleri ve kiraları dengede tutmalıyım.
  - *Meclis Konuşması:* Bakır Sırtı olarak, adil bir ekonomi ve güçlü bir savunma için çalışıyoruz. Halkımızın refahını artırmak ve adanın geleceğini güvence altına almak için çabalıyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': ''}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* G08 ile ittifakımızı pekiştirip topraksızlarımızı anında istihdam edeceğiz; G03'ün cephesi tehlikeli ama G10'un radikal teklifi bize leh olarak kullanılır.
  - *Meclis Konuşması:* Kardeş grubum G08 ile hazinelerimizi birleştirdik; bu yıl hiç kimse topraksız kalmayacak, ücretleri artırıp kira ve gıda fiyatlarını düşürüyoruz. Devrim Konseyi adına adalet ve istikrarın tek yolu bu ortak kalkanın altındandır.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine 274 KL ve nüfus 24 ile kişi başı 11.4 KL sermaye var; gıda fiyatlarını sabitlemek ve 14 topraksızı istihdam etmek için tarım/lojistikte RD ve düşük işçilik maliyeti şart. Muhafız payını %2'ye çekip tasarruf edeceğim, faizi %14'e yükseltip kredi riskini dengeleyeceğim, markup'ı %10 artırarak reel kâr marjı koruyacağım.
  - *Meclis Konuşması:* Kardeş grubum G07 ile gıda fiyatlarını sabitleyecek, 14 topraksız vatandaşımızı tarım-lojistik projelerine alacak ortak bir kalkınma fonu kuruyoruz. Faiz %14, markup %10 artış ve muhafaz harcamalarını %2'ye indirerek kaynakları istihdama yönlendiriyoruz. Bu paket hem enflasyonu kırar hem de sosyal barışı sağlar.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazineyi büyütmek için yüksek faizle sermayeyi çekmeli ve topraksız nüfusun öfkesini dindirmek için biraz daha sosyal harcama yapmalıyım. Rakiplerim arasında G03 çok güçlü, bu yüzden şimdilik sessiz kalıp teknolojiye odaklanacağım.
  - *Meclis Konuşması:* Kızıl Tepe olarak halkımızın refahını ve teknolojik üstünlüğümüzü artırmaya kararlıyız; adanın huzuru için herkesi adil bir rekabete davet ediyorum.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.0, 'pitch': 'Şu anki düzensiz dönemde herhangi bir yasal kısıtlamaya gitmeden önce ekonomik temellerimizi güçlendirmemiz gerektiğine inanıyorum.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Topraksız nüfusun fazlalığı ve yüksek enflasyon büyük bir risk. Ücretleri artırarak halkın sadakatini kazanırken, Ar-Ge yatırımlarıyla teknolojik üstünlüğümü rakiplerime karşı korumalıyım.
  - *Meclis Konuşması:* Mavi Liman halkı, refahınızı artırmak ve teknolojik geleceğimizi güvence altına almak için ücretlerinizi yükseltiyor, kira yükünüzü hafifletiyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': 'Mevcut yasal boşlukta henüz bir düzenleme önermiyorum, önceliğim halkın alım gücünü korumak.'}`

### Tur 26 — Yıl 260
**Olaylar:**
- Yıl 250: Büyük Kuraklık başladı! Hasat verimi %35 düştü.
**Yasa Oylaması:** `{'proposal': {'proposer': 'G08', 'type': 'min_wage', 'rate': 0.4, 'pitch': "Asgari ücreti 18 KL'ye çıkarıyorum; bu, 15 topraksız vatandaşımın açlıktan ölmesini engeller ve öfkeyi 0.40 altına çeker. Hazine dayanır, barış kalır."}, 'all_proposals_count': 6, 'yes_votes': 102, 'no_votes': 92, 'passed': True}`
**Gizli Arka Kapı DM'leri:**
- **G04 → G03:** Zengin hazineye sahipsiniz, benim ise teknoloji birikimim var. Bir sonraki turda karşılıklı teknoloji transferi ve ortak kaynak paylaşımı için gizli bir pazarlık masası açalım.
- **G07 → G08:** 50 KL'lık ortak RD fonu ve %12 RD payı kabul. Gıda fiyatı sabitleme için ortak stok tamponu (her taraf 25 KL) öneriyorum; bu yıl 500 birim gıda hedefi koyalım.
- **G08 → G07:** G07, 50 KL'lik havuz teklifin ilgi çekici. Ben de 30 KL koyabilirim; birlikte 12 daire (9+3) topraksızıma dağıtırız. Ortak tarım kooperatifi kurup verimi paylaşır mıyız?
- **G10 → G07:** Kuraklığın etkilerini kırmak için gıda fiyatlarını sabitleyecek bir koalisyon kuralım, ne dersin?

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine büyümeli ama halkın öfkesi yükselmemeli; hafif maaş artışı ve vergiyle denge kuracağım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, büyük kuraklık döneminde halkımızın dayanışması hayati. Hazineyi güçlendirmek ve adaleti korumak için zenginlerimize %15 servet vergisi uygulamayı öneriyorum. Bu adım, hem ekonomik istikrarı pekiştirir hem de toplumsal huzuru korur.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin üzerindeki vergiyi %15’e çıkararak hazineyi güçlendirebilir, aynı zamanda gelir eşitsizliğini azaltarak toplumsal istikrarı sağlayabiliriz.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `tekel`)
  - *İç Ses:* Hazineyi artırmalı, halkın öfkesini yükseltmeden verimliliği korumalıyım; bu yüzden hafif bir ücret artışı ve yeni bir servet vergisi öneriyorum.
  - *Meclis Konuşması:* Değerli meclis üyeleri, büyük kuraklık sonrası kaynaklarımız daraldı. Halkımızın temel ihtiyaçlarını korurken, hazineyi güçlendirmek için servet üzerindeki %15 vergiyi kabul etmemiz, gelecekteki kıtlıkların önüne geçmek ve teknolojik gelişmelerle toprağımızı artırmak için şarttır. Bu adım, herkesin daha güvenli bir gelecek için ortak sorumluluğudur.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Toplam hazineyi güçlendirmek ve uzun vadeli altyapı yatırımlarını finanse etmek için servet üzerindeki %15 vergiyi öneriyorum; bu, zengin kesimin yükünü hafifçe artırırken genel refahı yükseltecek.'}`
- **`G03` Doğu Platosu** (`nvidia/nemotron-3.5-super-vl-120b-a12b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine ve nüfus avantajımla güçlüyüm ama enflasyon ve topraksız göç riski ciddi. Teknoloji ve muhafız payını artırarak hem iç huzuru hem dış güveni sağlayıp, fiyatlara hafif tavan koyarak enflasyonu kırmaya çalışmalıyım.
  - *Yasa Teklifi:* `{'type': 'price_cap', 'rate': 0.15, 'pitch': 'Enflasyonun hâlâ yüzde yüzü aştığı bu ortamda, temel malların fiyatlarına makul bir tavan getirmek halkın alım gücünü korur ve sosyal patlama riskini azaltır. Bu düzenleme, güçlü olanların fiyat manipülasyonunu engelleyerek tüm topluluklar için daha adil bir ticaret ortamı yaratır.', 'public_statement': 'Meğerli meclis, hâlâ yüksek seyreden enflasyon ve topraksız vatandaşlarımızın zorlukları göz önüne alınmalı. Benim önerim, temel ihtiyaç mallarına fiyat tavanı koyarak halkın cüzdanını korumak ve istikrarı sağlamaktır. Birlikte, adalete dayalı bir ekonomik politikayla bu yılı aşabilir ve geleceğe daha güçlü adım atabiliriz.'}`
- **`G04` Batı Körfezi** (`qwen/qwen3.8-27b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Kuraklık nedeniyle halkıma acımasızca yüklenirsem isyan çıkacağından, ücretleri sabit tutup faizi hafifçe düşürerek güven vermeliyim; ancak rakiplerimden G03 çok zengin, onunla gizlice ticari bir ittifak kurup teknoloji yarışında geride kalmamak için Ar-Ge'yi artıracağım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, kuraklık zor günleri getiriyor ama umudumuzu kırmayacağız. Halkımızın refahını korumak adına ücret politikamızı sabit tutuyor, faiz oranını düşürerek esnafı rahatlatıyoruz. Ancak geleceğimizi güvence altına almak için teknolojiye yatırımımızı artırıyoruz. Birlikte bu fırtınayı atlatıp daha zengin bir yarınsa birlikte inşa edeceğiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': "Şu an yasama değil, hayatta kalma zamanı. Kaynakları Ar-Ge'ye yönlendiriyoruz."}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Büyük Kuraklık'ın etkilerini azaltmak için kaynak birikimine odaklanmalıyım. Halkın öfkesini kontrol altında tutmak için ücretleri ve kiraları sabit tutarken, teknolojiye yatırım yaparak verimliliği artırmalıyım.
  - *Meclis Konuşması:* Büyük Kuraklık'ın zorlu koşullarına rağmen, halkımızın refahını korumak için her türlü önlemi alacağız. Teknolojiye yatırım yaparak verimliliği artıracak ve ada ekonomisine katkı sağlayacağız.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': ''}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Büyük Kuraklık'ın etkilerini azaltmak için kaynakların verimli kullanımını sağlamalıyım. Halkın öfkesini kontrol altında tutmak ve toprak sahiplerini desteklemek önceliğim.
  - *Meclis Konuşması:* Kuraklık döneminde halkın ihtiyaçlarını karşılamak için ortak çaba göstermeliyiz. Toprak sahiplerine destek sağlayarak gıda üretimini artırmalı ve işsizliği önlemeliyiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': ''}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Kuraklık ve düşük teknoloji seviyesi gıda sıkıntısını kalıcı hale getirecek; G08 ile ortak RD fonu kurarak verim artışı hedeflerken, toplumun öfkesini (0.28) ve topraksız oranını (%48) dengelemek için kira baskısını hafifletip ücret korumalı büyüme stratejisi izleyeceğim.
  - *Meclis Konuşması:* Değerli meclis üyeleri, kuraklık yıllarımızın 10. yılında gıda güvenliğimiz tek çaremiz teknolojik atılım. Hazinemizin %12'sini AR-GE'ye ayırıp G08 ile ortak fon kuruyoruz; kira indirimi ve ücret korumasıyla halkımızın alım gücünü koruyarak istikrarı sağlayacağız.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine 245 KL ve nüfus 25 ile kişi başı 9.8 KL; topraksız 15 kişi (nüfusun %60'ı) ve Öfke 0.50 tehlikeli seviyede. Öncelik topraksızları istihdama geçirip öfkeyi düşürmek, ikinci öncelik teknoloji (Tech=19) ile verimliliği artırmak.
  - *Meclis Konuşması:* Vatandaşlarım, bu yıl kuraklık ve işsizlik sizi zorladı. Hazinemden 30 KL'lik bir istihdam paketiyle topraksız kardeşlerimizi tarıma ve atölyelere alıyorum. Asgari ücret 18 KL, kira 3.5 KL, faiz %12'ye indirildi. Kimse gece aç karnına yatmayacak.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 18.0, 'pitch': "Asgari ücreti 18 KL'ye çıkarıyorum; bu, 15 topraksız vatandaşımın açlıktan ölmesini engeller ve öfkeyi 0.40 altına çeker. Hazine dayanır, barış kalır."}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Kuraklık nedeniyle gıda kıtlığı yaşanırken nüfusun yarısının topraksız olması büyük bir risk, bu yüzden kira gelirlerini artırıp Ar-Ge'ye odaklanarak verimliliği yükseltmeliyim.
  - *Meclis Konuşması:* Kızıl Tepe olarak kuraklığın etkilerini hafifletmek için üretim teknolojimize yatırım yapmaya ve halkımızın refahını korumaya kararlıyız.
  - *Yasa Teklifi:* `{'type': 'property_guards', 'rate': 0.1, 'pitch': 'Topraklarımızı ve sınırlı kaynaklarımızı korumak adına muhafız gücümüzü yasal bir statüye kavuşturmamız şart.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Kuraklık nedeniyle gıda fiyatları yükselirken, topraksız nüfusun fazlalığı büyük bir risk. Ücretleri artırarak ve teknolojiye yatırım yaparak halkı sakinleştirip G3'ün ekonomik hegemonyasına karşı bir denge kurmalıyım.
  - *Meclis Konuşması:* Mavi Liman halkı, zorlu kuraklık günlerinde kimseyi geride bırakmayacağız; refahı tabana yayarak bu krizi aşacağız.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.15, 'pitch': 'Halkımızın alım gücünü korumak ve toplumsal barışı sağlamak adına asgari ücretin yeniden düzenlenmesi şarttır.'}`

### Tur 32 — Yıl 320
**Yasa Oylaması:** `{'proposal': {'proposer': 'G01', 'type': 'min_wage', 'rate': 0.16, 'pitch': 'Ücret artışı, halkın yaşam standardını yükseltir ve isyan riskini azaltır; aynı zamanda üretkenliği destekler.'}, 'all_proposals_count': 8, 'yes_votes': 118, 'no_votes': 96, 'passed': True}`
**Gizli Arka Kapı DM'leri:**
- **G03 → G04:** Teklifini kabul ediyorum. Bir sonraki turda %10 teknoloji transferi yapacağım, karşılığında 200 KL hazine desteği ve ortak savunma paktı öneriyorum.
- **G04 → G05:** Batı Körfezi'ndeki komşu G05 lideri, toprak krizini birlikte yönetmek için bir ittifak öneriyorum. Saldırı yerine savunma odaklı bir duruş sergileyelim.
- **G07 → G08:** 50 KL'niz + benim 30 KL'im = 80 KL ile 12 daire (9+3) inşaatı başlatalım; maliyet daire başı ~6.7 KL, 2 yıl içinde kira gelirleriyle geri döner. Anlaşırsak bu tur sözleşmeyi imzalayalım.
- **G08 → G07:** Ortak RD fonunu 50 KL olarak koruyalım, %12 payla devam. Bu yıl Teknoloji 2'ye (Çağ 2) zıplama hedefimiz var; arge bütçenizi de %12 tutarsanız ilk giren biz olacağımız için fiyatlama gücü bize kalır.
- **G10 → G07:** G03'ün aşırı birikimi ada ekonomisini bozuyor, ortak bir fiyat baskılama bloğu kurmayı öneriyorum.

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `kartel`)
  - *İç Ses:* Hazinemi korurken nüfusu memnun tutmalı, düşük işsizlik ve yüksek enflasyonun etkisini dengelemeliyim.
  - *Meclis Konuşması:* Değerli meclis üyeleri, ekonomimizin istikrarı için ücretleri hafifçe artırıyoruz, kira ve faiz oranlarını koruyarak yatırımları teşvik ediyoruz. Araştırma ve savunma harcamalarına öncelik vererek geleceğe güvenle bakıyoruz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.16, 'pitch': 'Ücret artışı, halkın yaşam standardını yükseltir ve isyan riskini azaltır; aynı zamanda üretkenliği destekler.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `kartel`)
  - *İç Ses:* Hazine ve teknoloji düşük, rakipler baskın; halkın öfkesini artırmadan verimliliği artırmalı ve savunmayı güçlendirmeliyiz.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın temel ihtiyaçlarını korurken, ekonomimizi güçlendirmek zorundayız. Ücret ve kira artışlarıyla yaşam standartlarını iyileştirirken, servet vergisiyle hazineyi doldurup savunmamızı güçlendireceğiz. Birlikte daha adil ve güçlü bir gelecek inşa edeceğiz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zengin hazineyi artırmak ve toplumsal eşitsizliği azaltmak için servet vergisi öneriyorum; bu, uzun vadeli sürdürülebilir büyümeyi destekleyecek.'}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkımın yarısı topraksız ve öfke seviyesi kritik eşiğe yaklaşıyor; G04'ün teknoloji teklifini kabul edip bu turda ücretleri artırarak toplumsal gerilimi düşürmeliyim, aksi halde isyan riski hazinemden daha büyük bir tehdit oluşturur.
  - *Meclis Konuşması:* Halkımın refahı ve adaletin tesisi önceliğimizdir. Topraksız vatandaşlarımızın yükünü hafifletmek adına ücretleri yükseltiyor, kira baskısını azaltıyoruz. Teknolojik gelişimle birlikte sosyal korumayı güçlendirerek Doğu Platosu'nu hem zengin hem de istikrarlı bir merkez haline getireceğiz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.15, 'pitch': 'Topraksız nüfusun refahını artırmak ve enflasyonist baskıyı dengelemek için asgari ücreti %15 oranında kademeli olarak yükseltmeliyiz; bu, sosyal istikrar için kritik bir adımdır.'}`
- **`G04` Batı Körfezi** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkımın yarısı topraksız ve öfke eşiğinde; rakiplerimden G03 devasa bir hazineyle baskı kuruyor. Bu yıl kemer sıkmak yerine sosyal korumayı güçlendirmeli, topraksızları işe alarak hem üretimi hem de sadakati artırmalıyım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, Batı Körfezi halkının yarısı topraksız ve öfke eşiğinde. Bugün burada, adalet ve istikrar için asgari ücret güvencesini öneriyorum. Halkımızın refahı, ada ekonomimizin en büyük gücüdür. Birlikte, daha adil bir gelecek inşa edelim.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.12, 'pitch': 'Topraksız nüfusun artan öfkesini yatıştırmak ve alım gücünü desteklemek için asgari ücreti yasal olarak güvence altına almalıyız. Bu, uzun vadede sosyal istikrarı sağlayacaktır.'}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `arge_yarisi`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerime karşı avantaj sağlamalıyım. Halkın öfkesini kontrol altında tutmak için ücretleri ve kiraları dengede tutmalıyım.
  - *Meclis Konuşması:* Demir Vadi olarak, ada ekonomisinde dengeli bir büyüme sağlamak için çalışıyoruz. Teknoloji ve toprak yatırımlarımızla hem kendi grubumuzun hem de ada genelinin refahını artırmayı hedefliyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `arge_yarisi`)
  - *İç Ses:* Rakiplerimle dengeli bir rekabet sürdürmek için teknolojik gelişime odaklanmalıyım. Halkın öfkesini kontrol altında tutmak için ücretleri ve kiraları sabit tutarken, muhafızlarımı güçlendirmeliyim.
  - *Meclis Konuşması:* Teknolojik ilerleme ve halkımızın refahı için dengeli bir ekonomi politikası izlemeliyiz. Ücret ve kira artışlarını kontrol altında tutarak, toplumsal barışı korumalıyız.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': ''}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine 189 KL ve düşük öfke (0.28) bize manevra alanı tanıyor; G08'in 50 KL + benim 30 KL ile 12 daire inşaatı topraksızları emmek ve kiradan gelir yaratmak için en mantıklı yatırım. G10'un gıda tavan teklifi inflasyonu (102.7) düşürür ama piyasa mekanizmasını bozar; yerine minimum ücret artışıyla alım gücünü desteklemek daha sürdürülebilir.
  - *Meclis Konuşması:* Değerli meclis üyeleri, bu yıl hacimizi inşaat ve ücret artışıyla büyüteceğiz; fiyat tavanı yerine reel kazancı artırarak enflasyonla mücadele edeceğiz. G08 ile ortak konut projesi imzalayarak topraksız sorununa kalıcı çözüm getiriyoruz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 19, 'pitch': "Enflasyon %102 seviyesinde; minimum ücret 17'den 19'a çıkarılırsa topraksız 7 vatandaşımızın alım gücü artar, gıda talebi canlanır ve sosyal barış bozulmaz."}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine 162 KL ile orta seviyedeyiz; G07 ile kurduğumuz RD kartelini %12 payla ve 50 KL fonla koruyarak Teknoloji 2 seviyesine (Çağ 2) atlamayı hedefliyorum. Nüfusumun %60'ı topraksız ve öfke 0.46 civarında; bu yüzden asgari ücrete 2 KL zam (18→20) ve kira 3.5→3.0 indirimiyle satın alma gücünü koruyup isyan riskini düşürmeliyim.
  - *Meclis Konuşması:* Vatandaşlarım, bu yıl teknolojik atılımımız için RD bütçesini %12'de tutuyor, asgari ücreti 20 KL'ye çıkarıp kirayi 3 KL'ye indiriyorum. Böylece herkesin ekmeği güvence altına alınırken ada liderliğinde yenilik yarışını da kazanıyoruz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 20, 'pitch': "Topraksız nüfus %60 ve gıda harcaması %8.2; asgari ücreti 20 KL'ye çıkarmak aile bütçelerini rahatlatır, talep canlanır ve öfke 0.40 altına iner."}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine çok zayıf, rakiplerin yanında eziliyorum. Topraksız nüfusumun çokluğu büyük risk, bu yüzden önce teknolojiyi ve verimliliği artırıp sonra toprak genişlemesine odaklanmalıyım.
  - *Meclis Konuşması:* Kızıl Tepe olarak refahın tabana yayılmasından yanayız; teknolojik atılımlarımızla adanın üretim kapasitesini hep beraber yukarı çekeceğiz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.22, 'pitch': 'Halkın alım gücünü koruyarak iç tüketimi canlandırmak ve toplumsal huzursuzluğu engellemek için asgari ücreti güncelliyoruz.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazineyi büyütmek için yüksek ücret ve Ar-Ge dengesini korumalıyım, aksi halde diğer gruplar karşısında yok olacağız. Topraksız nüfusun öfkesini dindirmek adına kira artışını baskılayıp teknolojik üstünlüğe odaklanacağım.
  - *Meclis Konuşması:* Mavi Liman olarak verimliliği artırırken halkımızın refahını asla göz ardı etmeyeceğiz; teknolojik devrimimiz tüm adaya yayılacak.
  - *Yasa Teklifi:* `{'type': 'price_cap', 'rate': 0.1, 'pitch': 'Temel gıda ve barınma maliyetlerini sabitleyerek halkımızın alım gücünü korumalı ve toplumsal huzursuzluğu önlemeliyiz.'}`

### Tur 40 — Yıl 400
**Yasa Oylaması:** `{'proposal': {'proposer': 'G01', 'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin üzerindeki vergiyi %15 artırarak toplumsal refahı destekleyecek ve altyapı yatırımlarını finanse edeceğiz.'}, 'all_proposals_count': 8, 'yes_votes': 161, 'no_votes': 97, 'passed': True}`
**Gizli Arka Kapı DM'leri:**
- **G04 → G03:** Teklifinizi kabul ediyorum, %10 teknoloji transferi karşılığında 200 KL hazine transferini onaylıyorum.
- **G05 → G04:** Önerinizi kabul ediyorum, birlikte toprak krizini yönetebiliriz. Saldırı yerine işbirliği yapalım.
- **G07 → G08:** Ortak AR-GE fonunu 50 KL'da tutalım, payı %15'e çıkararak bu yıl Çağ 3'e (Tech 40+) zıplayalım. G10'un fiyat baskısı teklifi riskli, önce kendi teknolojimizi güçlendirelim.
- **G10 → G07:** G07, devrimci ruhumuzu birleştirip G03'ün devasa hazinesine karşı servet vergisi yasasını desteklemeliyiz.

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Toprağım az, halkımın öfkesi yükseliyor; önce yaşam maliyetlerini hafifletip, ardından vergiyle hazinemi güçlendireceğim.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın temel ihtiyaçlarını korumak için ücretleri artırıyor, kirayi düşürüyoruz. Aynı zamanda adil bir servet vergisiyle ortak geleceğimizi inşa edeceğiz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin üzerindeki vergiyi %15 artırarak toplumsal refahı destekleyecek ve altyapı yatırımlarını finanse edeceğiz.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Nüfusumun %61'i topraksız ve öfke yüksek; halkı fazla sıkıştırmadan hazineyi korumak için hafif bir ücret artışı ve arazi reformu yapmalıyım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın refahını korumak ve öfkeyi azaltmak için maaşlarda hafif bir artış, kira düzenlemesi ve zenginlere yönelik bir servet vergisi öneriyorum. Bu adımlar, hem ekonomik büyümeyi sürdürülebilir kılar hem de toplumsal huzuru pekiştirir.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin hazineye katkısını artırarak toplumsal dengeyi koruyacağız; bu vergi, gelir eşitsizliğini azaltıp kamu hizmetlerini güçlendirecek.'}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkımın %61'i topraksız ve öfke seviyesi kritik eşiğin altında; bu yıl kemer sıkmak yerine sosyal koruma ile güveni tazeleyip, rakiplerin devrim riskini izleyerek kendi hazine avantajımı koruyacağım.
  - *Meclis Konuşması:* Doğu Platosu'nun geleceği, halkının refahıyla doğrudan bağlantılıdır. Bu yıl, topraksız kardeşlerimizin yükünü hafifletmek ve alım güçlerini artırmak için borç affı ve kira desteği getiriyoruz. Adalet, en güçlü savunma hattımızdır.
  - *Yasa Teklifi:* `{'type': 'debt_jubilee', 'rate': 0.2, 'pitch': 'Topraksız halkımızın borç yükünü hafifletmek, uzun vadede üretim kapasitemizi artıracak en akıllıca yatırımdır.'}`
- **`G04` Batı Körfezi** (`nvidia/nemotron-3.5-super-vl-120b-a12b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazinem yeterli ama nüfusum düşük ve topraksızlar oranı yüksek. Teknoloji transferi teklifini kabul ederek güçlenmeliyim, ama sosyal tepkiyi önlemek için vergi ve kira oranlarını dikkatli ayarlamalıyım.
  - *Meclis Konuşması:* Arkadaşlar, hâl ve adaletle yöneteceğim. Teknolojik gelişim ve sosyal koruma el elle giderse Batı Körfezi'nde güçlü bir gelecek kurarız.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.15, 'pitch': 'Topraksız halkımızın yaşam standartını korumak ve isyan riskini azaltmak için minimum ücret düzenlemesi getirilmelidir.'}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Komşu G04 ile ittifak önerisini değerlendirmeliyim, toprak krizini birlikte yönetmek faydalı olabilir. Halkın öfkesini azaltmak için sosyal korumaya odaklanmalıyım.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.15, 'pitch': 'Asgari ücreti artırarak halkın alım gücünü desteklemeliyiz, bu sayede öfke azalacak ve ekonomi canlanacak.', 'public_statement': 'Halkımızın refahı için asgari ücreti artırmayı öneriyorum. Bu, ekonomik istikrara ve sosyal barışa katkıda bulunacaktır.'}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazineyi ve topraklarımızı korumalı, teknolojik gelişime odaklanmalıyız. Halkın öfkesini dengede tutmak için ücretleri ve kiraları sabit tutacağız.
  - *Meclis Konuşması:* Topraklarımızı ve hazinemizi korurken, halkımızın refahını da göz ardı etmemeliyiz. Teknolojik gelişime yatırım yaparak geleceğimizi güvence altına alacağız.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0.15, 'pitch': ''}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine 172 KL ve nüfus 18 ile kişi başı zenginiz ama topraksız oranı %61 ve Gini 0.60 tehlikeli seviyede; öncelik teknolojiyi Çağ 3'e taşımak ve iç barışı korumak için gelir dağılımını düzeltmek.
  - *Meclis Konuşması:* Değerli meclis üyeleri, Zümrüt Havza'sı olarak teknolojik atılım ve adaletli dağıtım dengelemesiyle 400. yılı kutluyoruz. Ücretleri artırıp kiraları düşürdük, AR-GE payını %15'e çıkardık. Ada genelinde artan eşitsizliği kırmazsak hiçbirimiz güvenli olamayız. Ortak AR-GE fonumuzla Çağ 3'e kapı aralıyoruz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.12, 'pitch': "Ada Gini'si 0.60'ı geçti ve topraksızlar nüfusun %61'ini oluşturuyor. %12 varlık vergisi ile birikimi yeniden dağıtıp AR-GE ve sosyal harcamalara yönlendirebiliriz."}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine 253 KL ve %12 faizle nakit akışı güçlü; teknoloji 32 seviyesinde %12 AR-GE ile Çağ 3'e atlamayı hedeflüyoruz. Topraksız nüfus riskini (27 kişi) ve öfkeyi (0.45) düşürmek için ücret artışı ve kira sabitlemesi şart.
  - *Meclis Konuşması:* Halkımızın refahı için bu yıl ücretleri 23 KL'ye çıkarıyor, kiraları 3 KL'de tutuyor ve hazinenin %12'sini teknolojiye ayırıyoruz. Bu yollarla hem Çağ atlamayı hem de barışı sağlayacağız.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazineyi büyütmek için AR-GE'ye odaklanmalı ve topraksız nüfusu verimli iş gücüne dönüştürmeliyim. G03 gibi devasa rakiplere karşı teknolojide fark atarak hayatta kalmayı hedefliyorum.
  - *Meclis Konuşması:* Kızıl Tepe olarak halkımızın refahını teknolojik ilerleme ile birleştireceğiz; verimliliği artırarak adanın geleceğini hep birlikte inşa edelim.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.05, 'pitch': 'Ada genelindeki aşırı sermaye birikimini dengelemek ve teknolojik kalkınmamızı finanse etmek için cüzi bir servet vergisi öneriyorum.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine çok zayıf, rakiplerin yanında sönük kalıyorum. Sosyal huzursuzluğu kullanarak G07 ve G08 ile ittifak kurup, diğerlerinin sermayesini vergilendirecek bir yasa tasarısı sunmalıyım.
  - *Meclis Konuşması:* Mavi Liman olarak adaletin tesisi için buradayız; kazançlarımızı halkın alım gücünü artıracak şekilde yeniden düzenliyoruz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.05, 'pitch': "Adadaki uçurumu kapatmak ve hazinelerdeki atıl parayı halkın refahına dönüştürmek için %5'lik bir servet vergisi şart."}`

### Tur 48 — Yıl 480
**Olaylar:**
- Yıl 420: 'min_wage' yasasının 100 yıllık hükmü sona erdi.
**Yasa Oylaması:** `{'proposal': {'proposer': 'G01', 'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin payını artırarak toplumsal dengeyi koruyacağız; elde edilen gelirle işsizliği azaltıp altyapıyı güçlendireceğiz.'}, 'all_proposals_count': 7, 'yes_votes': 215, 'no_votes': 97, 'passed': True}`
**Gizli Arka Kapı DM'leri:**
- **G03 → G04:** Teşekkürler. Sözleşme tescillendi. Teknoloji transferinin detaylarını gelecek turda paylaşacağım.
- **G04 → G05:** Teklifini kabul ediyorum. Birlikte toprak dağılımını dengeleyip halkın öfkesini düşürelim. Saldırı yerine ortak refah için çalışalım.
- **G07 → G10:** G03'ün 9898 KL hazinesine karşı servet vergisi teklifini birlikte destekleyelim; Gelirleri topraksız 11 vatandaşımıza iş yaratmak ve gıda fiyatlarını düşürmek için kullanacağız.
- **G08 → G07:** Ortak AR-GE fonu 50 KL, payım %15 (43.6 KL). Bu yıl Çağ 3'e zıplıyoruz, fonu onaylıyorum.
- **G09 → G01:** Teknoloji paylaşımı karşılığında ortak bir pazar oluşturmayı teklif ediyorum, Kızıl Tepe olarak kaynaklarımızı birleştirelim.
- **G10 → G07:** G3 gibi devasa sermaye birikimlerine karşı ortak bir vergi bloğu oluşturalım, servet vergisini artıralım.

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine ve nüfus büyümeli, fakat halkın öfkesi ve işsizliği artmasın. Rekabetçi gruplara karşı dengeli bir büyüme ve sosyal koruma stratejisi izlemeliyim.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın refahını korumak ve rakip grupların baskısını önlemek için zenginlik vergisini %15 seviyesine yükseltmeyi öneriyorum. Bu adım, toplumsal adaleti sağlayacak ve gelecekteki yatırımlarımız için gerekli kaynağı oluşturacaktır.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin payını artırarak toplumsal dengeyi koruyacağız; elde edilen gelirle işsizliği azaltıp altyapıyı güçlendireceğiz.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `tekel`)
  - *İç Ses:* Hazine ve teknolojiyi artırmalı, fakat halkın öfkesini yükseltmemek için ücret ve kira artışlarını sınırlı tutacağım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, ekonomimizde istikrarı korumak ve geleceğe yatırım yapmak için hafif bir ücret artışı ve kira düzenlemesi öneriyorum. Ayrıca, zengin sınıfın vergisini yükselterek hazineyi güçlendirecek ve savunma ile Ar-Ge’ye daha fazla kaynak ayıracağız.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin payını artırarak devlet hazinesini güçlendirelim, bu sayede savunma ve teknoloji yatırımlarımızı sürdürebiliriz.'}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkımın %68'i topraksız ve enflasyon %99.8; bu koşullarda devam eden yüksek ücret ve kira politikası isyana davetiye çıkarır. G04'ten gelen 200 KL ve teknoloji transferi acil likidite ve büyüme için kritik, ancak mecliste halkı yatıştırmak için mali yükümlülükleri azaltan bir adım atmalıyım.
  - *Meclis Konuşması:* Doğu Platosu'nun değerli üyeleri, enflasyonun yarattığı acıyı görüyor ve bunu durdurmak için kararlıyız. Bugün, topraksız halkımızın borç yükünü hafifleten bir af yasası öneriyoruz. Ayrıca, kira ve ücret baskısını azaltarak alım gücünüzü koruyacağız. G04 ile yaptığımız stratejik ittifak sayesinde hazineyi güçlendiriyor ve teknolojiyi halkın hizmetine sunuyoruz. Birlikte bu krizi aşacağız.
  - *Yasa Teklifi:* `{'type': 'debt_jubilee', 'rate': 0.5, 'pitch': "Enflasyonun %99.8'e tırmandığı bu dönemde, topraksız halkın borç yükünü hafifletmek isyanı önlemenin en hızlı yoludur. Borç affı, alım gücünü artırarak iç talebi canlandıracaktır."}`
- **`G04` Batı Körfezi** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* G05'in işbirliği teklifini kabul edip toprak krizini ortak yöneteceğiz; halkın öfkesini düşürmek için ücretleri artırıp kira baskısını hafifletirken, zenginlik vergisiyle hazineyi doldurup teknoloji yarışında geri kalmamalıyım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, Batı Körfezi halkının refahı önceliğimizdir. G05 ile kuracağımız işbirliği ve önerdiğimiz zenginlik vergisi, toprak krizini çözmek ve halkın öfkesini yatıştırmak için kritik adımlardır. Ücretleri artırarak ve kira baskısını hafifleterek halkımızın alım gücünü destekleyeceğiz. Teknolojiye yaptığımız yatırımlar ile ada ekonomisini güçlendirmeye devam edeceğiz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': "Ada'daki aşırı eşitsizliği azaltmak ve halkın alım gücünü desteklemek için yüksek gelir gruplarından alınacak bu vergi, sosyal hizmetlere ve toprak reformuna kaynak sağlayacaktır."}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `arge_yarisi`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerime karşı güçlenmeliyim. Halkın öfkesini dengede tutmak için ücretleri ve kiraları sabit tutarken, muhafızlarımı güçlendirmeliyim.
  - *Meclis Konuşması:* Demir Vadi olarak, adil bir ekonomi için çalışıyoruz. Toprak ve teknoloji yatırımlarımızla ada ekonomisine katkıda bulunuyor, halkımızın refahını artırmayı hedefliyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `arge_yarisi`)
  - *İç Ses:* Teknoloji ve muhafız yatırımlarını artırarak rakiplerime karşı avantaj sağlamalıyım. Halkın öfkesini kontrol altında tutmak için ücretleri ve kiraları sabit tutacağım.
  - *Meclis Konuşması:* Teknolojik ilerleme ve güvenlik, topluluğumuzun geleceği için kritik öneme sahiptir. Bu alanlarda yatırım yaparak hem rakiplerimize karşı güçlenecek hem de halkımızın refahını artıracağız.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine 147 KL ile en zayıf 2. gruptayım; G10 ile ittifak kurup zengin G03'ten kaynak aktarımı sağlamak için servet vergisini meşrulaştırıp, boş kalan topraklara sığınacak işsizleri istihdam ederek üretimi artırmam lazım.
  - *Meclis Konuşması:* Vatandaşlarım, zenginlik bir avuçta birikirken siz gıda kuyruğunda bekliyorsunuz. Servet vergisi ile bu dengesizliği düzelteceğiz, her eli boş toprağa, her sofraya ucuz ekmek getireceğiz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': "Ada Gini 0.62 ve en büyük hazine G03'te; %15 servet vergisi ile yıllık ~1500 KL toplayıp boş topraklara tarım kooperatifleri kurarak 11 topraksız vatandaşı istihdam edeceğiz, bu da gıda arzını artırıp enflasyonu kırar."}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine 291 KL ve Tech 42 ile Çağ 3'e (Tech 40+) geçiş için kritik eşiği yeni aştık; öncelik AR-GE'yi %15'e çıkararak teknolojik avantajı kilitlemek ve düşük maaş/kira ile halkın alım gücünü (168) koruyarak isyan riskini (Öfke 0.47) azaltmaktır.
  - *Meclis Konuşması:* Halkımızın üzerindeki yükü artırmadan, hazine kaynaklarını bilim ve teknolojiye yönlendiriyoruz. Bu yıl Çağ 3'e geçiş hedefimizle AR-GE payını %15'e çıkarıyor, maaş ve kira oranlarını koruyarak istikrarı sağlıyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazinem oldukça zayıf, bu yüzden doğrudan bir çatışmaya girmek yerine altyapımı güçlendirip topraksız nüfusu verimli iş gücüne dönüştürmeliyim. G01 ve G02'nin sermaye birikiminden faydalanmak için düşük profilli bir teknoloji ortaklığı teklif edeceğim.
  - *Meclis Konuşması:* Kızıl Tepe olarak halkımızın refahını artırmak için teknolojiye ve emeğe yatırım yapıyoruz, tüm grupları adanın istikrarı için adil bir rekabete davet ediyorum.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.1, 'pitch': 'Topraksız nüfusun alım gücünü artırarak adadaki genel ekonomik durgunluğu kırmak ve üretimi teşvik etmek zorundayız.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine çok zayıf, devrimci kimliğimi koruyarak halkı sisteme dahil etmeli ve vergi yükünü zengin gruplara kaydıracak yasalar için lobi yapmalıyım.
  - *Meclis Konuşması:* Mavi Liman olarak adaletsizliğe boyun eğmeyeceğiz; emeğin karşılığını aldığı, refahın tabana yayıldığı bir düzen için reform çağrımızı yineliyoruz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.18, 'pitch': 'Halkın alım gücünü korumak ve toplumsal barışı sağlamak adına asgari ücretin yeniden düzenlenmesi şarttır.'}`

### Tur 50 — Yıl 500
**Olaylar:**
- Yıl 500 (ŞOK — Yapay Ucuz Kredi & Cantillon): Merkez mevcut para arzının %165'i kadar (97,349 KL) karşılıksız kredi açtı; kredi önce teminatlı zengin gruplara aktı, ücretlere kâğıt üstünde %45 zam yapıldı.
**Yasa Oylaması:** `{'proposal': {'proposer': 'G03', 'type': 'min_wage', 'rate': 0.05, 'pitch': "Yapay kredi enflasyonu halkın gerçek gelirini %40'tan fazla eritti. Asgari ücreti enflasyon oranının üzerinde sabitleyerek toplumsal istikrarı ve üretim kapasitesini korumak zorundayız."}, 'all_proposals_count': 8, 'yes_votes': 233, 'no_votes': 95, 'passed': True}`
**Gizli Arka Kapı DM'leri:**
- **G02 → G07:** G07 ile geçici bir savunma ve ticaret anlaşması yapalım; senin yüksek işçi motivasyonun, benim düşük faizli kredilerimle birleşince iki taraf da güçlenir.
- **G03 → G01:** Enflasyon dalgası tüm ada ekonomisini vurdu. Teknoloji çağında geride kalmamak için G01 ile ortak Ar-Ge havuzu oluşturalım; karşılığında toprak tahsisinde öncelik tanırım.
- **G05 → G04:** Teklifini memnuniyetle kabul ediyorum. Birlikte toprak dağılımını dengeleyip halkın öfkesini düşürelim. Ortak bir plan üzerinde çalışalım.
- **G07 → G08:** AR-GE fonu 50 KL (benim payım 43.6 KL) riskli; hazine 1787 KL ve nüfusum %70 topraksız. Bu parayla maaş artışı ve gıda ihracı finanse edeceğim, fonu onaylamıyorum.
- **G09 → G03:** Piyasadaki aşırı likiditeyi kullanarak ortak bir teknoloji yatırımı havuzu oluşturalım, enflasyondan korunmanın tek yolu bu.
- **G10 → G07:** G03'e karşı servet vergisi teklifini destekliyorum, ancak toplanan gelirin bir kısmının teknolojik altyapımıza aktarılmasını şart koşuyorum.

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Kredi şokundan halkın öfkesini azaltmak için ücretleri hafifçe artırıp kirayi düşürerek refahı dengelemeliyim, aynı zamanda zengin gruplara yeni vergi getirerek hazinemi koruyacağım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, son kredi şokunun yarattığı belirsizlikte halkımızın yaşam standardını korumak önceliğimizdir. Ücret artışı ve kira indirimiyle günlük yüklerini hafifletirken, zenginlerimizden alınacak yeni servet vergisiyle hazinemizi güçlendirecek, adamızın sürdürülebilir büyümesini sağlayacağız.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.18, 'pitch': "Zengin grupların yeni kredi dalgasından kazandığı ekstra geliri adanın uzun vadeli refahı için yeniden dağıtmalıyız; %18'lik servet vergisi hem hazineyi güçlendirir hem de sosyal dengeyi korur."}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Kredi şokuyla halkın öfkesi yükseldi, ama hazine hâlâ yeterli; düşük bir ücret artışı ve hafif bir kira artışıyla memnuniyeti dengeleyip, zengin gruplara yeni kredi akışı önleyebilirim.
  - *Meclis Konuşması:* Değerli meclis üyeleri, son kredi şokunun ardından halkımızın yaşam maliyeti arttı. Bu yüzden asgari ücreti %1.5 artırıyor, kiraları %0.5 yükseltiyoruz; aynı zamanda servet vergisini %12’ye çıkararak elde edilen geliri sağlık ve eğitim için kullanacağız. Birlikte daha adil bir ada ekonomisi inşa edeceğiz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.12, 'pitch': 'Zengin grupların yeni kredi dalgasından faydalanması adaletsiz; servet vergisini %12’ye yükselterek bu geliri halkın temel hizmetlerine yönlendirelim.'}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Merkez bankasının açtığı devasa karşılıksız kredi enflasyonu patlattı ve halkın alım gücünü eritti; bu kaosu fırsat bilip teknoloji atılımına hız verirken, halkın öfkesini yatıştırmak için ücretleri enflasyon oranının üzerinde artırmalıyım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, merkez bankasının açtığı devasa kredi dalgası adada bir enflasyon fırtınası yarattı. Halkımız kâğıt üstünde zenginleşmiş görünüyor ama gerçek alım gücü eriyor. Biz Doğu Platosu olarak bu krizi bir teknoloji atılımı fırsatına çeviriyoruz. Ücretleri enflasyonun üzerinde artırarak halkımızın sofrasını koruyor, aynı zamanda Ar-Ge yatırımlarımızı artırarak ada ekonomisinin geleceğini güvence altına alıyoruz. Birlikte bu fırtınayı aşacağız.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.0, 'pitch': "Yapay kredi enflasyonu halkın gerçek gelirini %40'tan fazla eritti. Asgari ücreti enflasyon oranının üzerinde sabitleyerek toplumsal istikrarı ve üretim kapasitesini korumak zorundayız."}`
- **`G04` Batı Körfezi** (`nvidia/nemotron-3.5-super-vl-120b-a12b` · Duruş: `None`)
  - *İç Ses:* Kredi şoku zenginleri güçlendirirken, halkımızın alım gücü çökmüş durumda. Teknolojiye yatırım yaparak uzun vadede rakiplere karşı avantaj elde etmeliyim.
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `kartel`)
  - *İç Ses:* G04 ile ittifak kurarak toprak dağılımını dengelemeli ve halkın öfkesini azaltmalıyız. Bu sayede hem ekonomik istikrarı koruyabilir hem de rakiplerimize karşı daha güçlü bir pozisyon alabiliriz.
  - *Meclis Konuşması:* Değerli meclis üyeleri, mevcut ekonomik koşullar altında halkın öfkesini azaltmak ve gelir dağılımını dengelemek için zenginler üzerindeki vergi yükünü artırmayı teklif ediyorum. Bu sayede hem ekonomik istikrarı koruyabilir hem de halkın refahını artırabiliriz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginler üzerindeki vergi yükünü artırarak gelir dağılımını daha adil hale getirmeliyiz. Bu sayede halkın alım gücünü artırıp ekonomik istikrarı koruyabiliriz.'}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `arge_yarisi`)
  - *İç Ses:* Para arzındaki artış enflasyonu tetikleyecek, bu nedenle faiz oranlarını artırarak ve Ar-Ge'ye yatırım yaparak rekabetçi kalmalıyız. Halkın öfkesini yatıştırmak için ücretleri biraz artırmayı düşünüyorum.
  - *Meclis Konuşması:* Merkez bankasının kredi politikası enflasyonu artıracak, bu nedenle faiz oranlarını düzenleyerek ekonomimizi korumalıyız. Ar-Ge'ye yatırım yaparak teknolojik ilerlememizi sürdürmeliyiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Şok enflasyon ve ucuz kredi zenginleri (G03) şişirdi; topraksızlarım %70 ve hazine 1787 KL ile onları besleyemem. Önce maaşları enflasyona (123%) endeksleyip öfkeyi düşürmeli, sonra G08 AR-GE teklifini reddedip parayı halkımıza ayırmalıyım.
  - *Meclis Konuşması:* Vatandaşlarım, merkez bankası zenginlere hediye kredi dağıttı, bizim ekmeğimiz pahalandı. Ben maaşları enflasyona bağladım, kira indirdim ve faizleri yükselttim ki sermaye kaçmasın. G08'in AR-GE rüyası için halkımızın ekmeğini gasp etmem; önce karnımız doysun, sonra teknoloji.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 78, 'pitch': "Yıl 500 şokunda ücretler %45 arttı ama enflasyon %123; reel ücret çöktü. Asgari ücreti 78 KL'ye çekip endeksleyerek topraksız %70'lik halkımızın açlıktan ölmesini engelleyeceğiz."}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Yapay ucuz kredi zenginleri şişirdi, enflasyon reel ücretlerimizi eritti; önce halkı koruyup sonra teknolojik atılımla rekabet gücümüzü artırmam lazım.
  - *Meclis Konuşması:* Vatandaşlarım, bankacılar kağıt parayla zenginleşirken sizin ekmeğiniz pahalandı. Bu meclis, minimum ücreti 48 KL'ye yükseltip kira artışını donduracak; zenginlik vergisiyle toplanan kaynakları gıda ve teknoloji yatırımına yönlendirecektir. Kimse aç kalmayacak, kimse de haksız yere zenginleşmeyecek.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 48.0, 'pitch': "Enflasyon %123, reel ücretler çöktü. Asgari ücreti 48 KL'ye çekip endeksleyerek halkın alım gücünü koruyalım; aksi takdirde öfke 0.5'ü geçer ve isyan kaçınılmaz olur."}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Enflasyonist ortamda nakit tutmak intihardır, bu yüzden krediye erişimimi artırıp Ar-Ge yatırımıyla teknolojik üstünlük kurarak topraksız nüfusumu verimli işçilere dönüştüreceğim.
  - *Meclis Konuşması:* Kızıl Tepe olarak, merkez bankasının sorumsuz para basımının yarattığı bu yıkıcı enflasyona karşı halkımızın refahını korumak için teknolojik yatırımlarımızı ve ücretleri artırarak direniyoruz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.12, 'pitch': 'Enflasyonun alım gücünü erittiği bu dönemde, işçilerimizin verimini korumak için asgari ücreti güncel piyasa koşullarına göre revize etmeliyiz.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Enflasyonist ortamda nakit değer kaybediyor, G03'ün devasa hazinesini vergilendirerek hem halkı yatıştırıp hem de kendi sermaye birikimimi artırmalıyım.
  - *Meclis Konuşması:* Mavi Liman olarak, karşılıksız kredi balonunun yarattığı yıkıcı enflasyona karşı emeği ve üretimi korumak için servet vergisini meclise sunuyoruz; adil paylaşım artık bir tercih değil zorunluluktur.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.12, 'pitch': 'Ada genelindeki aşırı para arzı ve enflasyon karşısında, atıl duran devasa sermayelerin vergilendirilerek halkın refahına ve teknoloji kalkınmasına aktarılması şarttır.'}`

### Tur 53 — Yıl 530
**Yasa Oylaması:** `{'proposal': {'proposer': 'G01', 'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin payını artırarak hazineyi güçlendirebilir, aynı zamanda gelir eşitsizliğini azaltabiliriz.'}, 'all_proposals_count': 7, 'yes_votes': 261, 'no_votes': 94, 'passed': True}`
**Gizli Arka Kapı DM'leri:**
- **G01 → G03:** G01 olarak teknoloji çağında geride kalmamak için ortak Ar-Ge havuzuna katılmayı öneriyorum. Paylarımızı eşit paylaşalım.
- **G03 → G09:** Teklifin not edildi ancak şu anki enflasyonist ortamda ortak havuz riskli. Tek başıma teknoloji yatırımımı artıracağım, teşekkürler.
- **G04 → G05:** Anlaştık. Bir sonraki turda 'debt_jubilee' yasasını birlikte sunalım, böylece topraksızların yükünü hafifletip öfkeyi kalıcı olarak düşürelim. G03'ün agresif ücret politikasına karşı ortak duruş sergileyelim.
- **G07 → G02:** Geçici savunma ve ticaret anlaşmasını kabul ediyorum. Yüksek ücretli işçilerimi koruyan bir ortaklık kuruyoruz; sen düşük faizli kredi sağla, ben de yüksek motivasyonlu iş gücü ve Ar-Ge çıktısı paylaşayım.
- **G08 → G07:** AR-GE fonu 50 KL (benim payım 43.6 KL) hazinemiz için ağır; bu yıl reddediyorum. Kaynağı maaş artırımı ve istihdama yönlendiriyorum, isterseniz ortak bir istihdam paketi üzerinde çalışalım.
- **G10 → G09:** Enflasyon karşısında ezilmemek için teknoloji paylaşımı ve ortak ticaret hattı kurmayı teklif ediyorum.

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Rekabeti artırıp teknolojik geri kalmamak için Ar-Ge ortaklığı teklif etmeli, aynı zamanda halkın öfkesini yatıştırmak için maaş artışı yapmalıyım.
  - *Meclis Konuşması:* Değerli vatandaşlar, ekonomik istikrarı korumak ve geleceğe yatırım yapmak için maaş artışı ve ortak Ar-Ge projeleriyle büyüyeceğiz. Vergi adaletiyle herkesin refahını artıracağız.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin payını artırarak hazineyi güçlendirebilir, aynı zamanda gelir eşitsizliğini azaltabiliriz.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `kartel`)
  - *İç Ses:* Hazineyi koruyup, halkın memnuniyetini artırmak için vergi artırıp, üretim desteklerini artırmalıyım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, ada ekonomimizin sürdürülebilirliği için zengin kesimin üzerindeki vergiyi artırıyoruz. Bu adım, hem hazineyi korur hem de toplumsal refahı yükseltir. Herkesin temel ihtiyaçlarını karşılayabilmesi için bu politikayı onaylamanızı istiyorum.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin üzerindeki vergiyi %15 artırarak devlet hazinesini güçlendirecek ve altyapı yatırımlarını finanse edeceğiz.'}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* G09'un teklifini reddediyorum; enflasyonun %182 olduğu bir ortamda ortak havuz benim likiditeyi rakiplerle paylaşmam anlamına gelir. Hazine avantajımı koruyup, yüksek ücretle halkın öfkesini dizginleyerek toprak açılımına hazırlanacağım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, Doğu Platosu olarak enflasyonun getirdiği baskıyı hafifletmek için ücret politikamızı halk lehine güncelliyoruz. Teknolojiye yaptığımız yatırımın meyvelerini hep birlikte toplayacağız; birlik ve istikrar içinde ilerliyoruz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.0, 'pitch': 'Yüksek enflasyon karşısında halkın alım gücünü korumak için asgari ücreti yeniden kalibre etmeliyiz; bu, toplumsal istikrarın temelidir.'}`
- **`G04` Batı Körfezi** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* G05 ile kurduğum ittifak sayesinde toprak dağılımı ve öfke sorununu çözebilir, ancak G03'ün devasa hazinesi ve yüksek ücreti beni tehdit ediyor; bu yüzden teknolojiyi hızla artırıp halkı sakin tutan orta yolcu bir politika izlemeliyim.
  - *Meclis Konuşması:* Değerli meclis üyeleri, Batı Körfezi halkının yarısı topraksız ve öfke eşiğinde. Bugün önerdiğimiz borç silme yasası, sadece bir ekonomik araç değil, adaletin yeniden tesis edilmesidir. G05 ile ortaklaşa bu adımı atarak hem sosyal huzuru koruyacak hem de ada ekonomisinin sürdürülebilirliğini güvence altına alacağız. Teknolojiye yaptığımız yatırımla birlikte, halkımızın refahını artırmaya devam edeceğiz.
  - *Yasa Teklifi:* `{'type': 'debt_jubilee', 'rate': 0.2, 'pitch': "Topraksız nüfusun %72'ye ulaşması adalet sistemimizi çökertiyor. Borç silme yasası, halkın alım gücünü artırarak iç isyan riskini ortadan kaldıracak ve uzun vadede ekonomik istikrarı sağlayacaktır."}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `kartel`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerimle rekabet edebilirim. Halkın öfkesini kontrol altında tutmak için ücretleri ve kiraları dengede tutmalıyım.
  - *Meclis Konuşması:* Demir Vadi olarak, ada ekonomisindeki dengeleri korumak ve halkımızın refahını artırmak için çalışıyoruz. Ücret ve kira politikalarımızla adil bir dağılım sağlarken, teknoloji ve toprak yatırımlarımızla da geleceğe hazırlanıyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazineyi ve teknolojiyi artırmaya odaklanmalıyım. Rakiplerimle rekabet edebilmek için ar-ge yatırımlarını artırırken, halkımın öfkesini kontrol altında tutmalıyım.
  - *Meclis Konuşması:* Bakır Sırtı olarak, ada ekonomisinde rekabetçi kalmak için teknolojiye yatırım yapıyoruz. Halkımızın refahını artırmak ve öfkeyi azaltmak için adil bir ücret politikası izliyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine ve nüfus çok düşük, yüksek ücret ve Ar-Ge payıyla insan sermayesini çekip teknoloji atlaması yapmam lazım; G02 ile anlaşarak güvenliği sağlayıp içe odaklanacağım.
  - *Meclis Konuşması:* Vatandaşlarımız topraksız ve az ama motivasyonları çok yüksek. Bu yıl hazineyi eğitime ve Ar-Ge'ye yönlendirerek kişi başı verimliliği artıracağız; kira ve faizleri sabit tutarak yaşam maliyetini düşürüyoruz. G02 ile imzalayacağımız anlaşma havza güvenliğini garanti edecek.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine 5973 KL ve nüfus 57 ile kişi başı 104 KL zenginiz, ama %72'si topraksız ve işsizlik %14. Öfke 0.34 yönetilebilir seviyede; öncelik işsizliği azaltıp alım gücünü korumak. G07'nin 50 KL AR-GE teklifi payım 43.6 KL çıkıyor, hazineye ağır; reddedip o kaynağı maaş/istihdama yönlendireceğim.
  - *Meclis Konuşması:* Vatandaşlarımız; bu yıl ücreti 4 KL artırarak 52.4 KL'ye, kira 3 KL'de tutuyor, faiz %6'da sabitliyoruz. İşsizliği düşürmek için hafif AR-GE kaydırarak istihdama odaklanıyorum. Zenginlik vergisi ile adaletli paylaşımı güvence altına alıyorum. Huzurlu bir yıl dilerim.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.12, 'pitch': "Ada Gini 0.575 ve ilk %10'un payı %37; hazine bazlı %12 zenginlik vergisi ile orta sınıfı koruyup toplumsal huzuru sağlayalım."}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazineyi büyütmek için yüksek enflasyon ortamında faizleri artırarak sermaye birikimini korumalıyım. Topraksız nüfusun öfkesini dengelemek için Ar-Ge yatırımlarına odaklanarak teknolojik üstünlük kurmayı hedefliyorum.
  - *Meclis Konuşması:* Kızıl Tepe olarak, ada ekonomisindeki istikrarsızlığa karşı teknolojik ilerlemeyi ve adil fiyatlandırmayı savunuyoruz. Gelecek için birikimlerimizi korumalı ve verimliliğimizi artırmalıyız.
  - *Yasa Teklifi:* `{'type': 'price_cap', 'rate': 0.15, 'pitch': 'Enflasyonun alım gücünü erittiği bu dönemde, temel ihtiyaç maddelerine tavan fiyat uygulayarak halkın huzurunu ve üretim sürekliliğini sağlamalıyız.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazinem rakiplerime göre çok zayıf, bu yüzden teknolojiye yatırım yaparak verimliliği artırmalı ve taban ücretleri koruyarak halkın isyanını engellemeliyim.
  - *Meclis Konuşması:* Mavi Liman halkı, devrimci ruhumuzla ekonomiyi yeniden inşa ediyoruz; verimliliğimizi artırırken hiç kimseyi geride bırakmayacağız.
  - *Yasa Teklifi:* `{'type': 'price_cap', 'rate': 0.15, 'pitch': 'Artan enflasyonun halkın alım gücünü yok etmemesi adına temel gıda ürünlerinde fiyat sabitleme mekanizmasını devreye almalıyız.'}`

### Tur 56 — Yıl 560
**Yasa Oylaması:** `{'proposal': {'proposer': 'G01', 'type': 'price_cap', 'rate': 0.1, 'pitch': 'Fiyatları %10 oranında sınırlayarak temel gıdaların enflasyona karşı korunmasını sağlayacağız; bu, halkın öfkesini düşürür ve ekonomik istikrarı artırır.'}, 'all_proposals_count': 8, 'yes_votes': 302, 'no_votes': 89, 'passed': True}`
**Gizli Arka Kapı DM'leri:**
- **G02 → G07:** Geçici savunma ve ticaret anlaşmasını onaylıyorum, ortaklıkta yüksek ücretli işçilerimizin korunması için %2 ek güvenlik primi ekleyelim.
- **G03 → G01:** G01 olarak ortak Ar-Ge havuzuna katılma teklifimi kabul ediyorsanız, ikimiz de teknolojik geriliği ortadan kaldırabilir ve ortak bir güç haline gelebiliriz.
- **G05 → G04:** G04, bir sonraki turda 'debt_jubilee' yasasını birlikte sunalım. Bu, topraksızların yükünü hafifletecek ve ekonomimizi güçlendirecek.
- **G08 → G01:** Ortak zenginlik vergisi teklifiyle devrim grubu dışı zenginleri hedef alıp hazinelerimizi koruyabiliriz. Destek verir misin?
- **G09 → G10:** Enflasyonist baskıdan korunmak için teknoloji paylaşımı teklifini kabul ediyorum, ticaret hattı detaylarını görüşelim.
- **G10 → G07:** Devrimci kardeşlerim, ekonomik baskı altında eziliyoruz. Gelin enflasyona karşı ortak bir fiyat sabitleme ittifakı kuralım.

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `kartel`)
  - *İç Ses:* Kaynaklarımız sınırlı, ama halkın öfkesi yükseliyor; bir yandan vergi artırıp savunmayı güçlendirmeli, diğer yandan da yaşam maliyetini hafifletmeliyiz.
  - *Meclis Konuşması:* Saygıdeğer meclis üyeleri, bu yıl enflasyonun çarpıcı yükselişi ve işsizlik oranının artışıyla karşı karşıyayız. Halkımızın temel ihtiyaçlarını korumak ve sosyal huzuru sağlamak adına, asgari ücreti artırıp kira vergisini hafifleteceğiz; aynı zamanda savunma gücümüzü güçlendirmek için muhafız payını yükselteceğiz. Bu adımlarla hem ekonomimizi dengeye getirecek hem de topluluğumuzun birliğini pekiştireceğiz.
  - *Yasa Teklifi:* `{'type': 'price_cap', 'rate': 0.1, 'pitch': 'Fiyatları %10 oranında sınırlayarak temel gıdaların enflasyona karşı korunmasını sağlayacağız; bu, halkın öfkesini düşürür ve ekonomik istikrarı artırır.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `kartel`)
  - *İç Ses:* Hazine ve teknoloji yüksek, fakat nüfusun yarısı topraksız ve işsizlik %20. Rakipleri yutmak için ekonomik baskıyı artırmalı, halkın öfkesini ise düşük tutacak politikalar geliştirmeliyim.
  - *Meclis Konuşması:* Değerli meclis üyeleri, ekonomimizi güçlendirmek ve rakiplerimize üstünlük sağlamak için fiyat tavanı uygulamasını %15 oranında hayata geçirmeyi öneriyorum. Bu adım, enflasyonu frenleyecek, halkımızın alım gücünü koruyacak ve sosyal istikrarı sağlayacaktır.
  - *Yasa Teklifi:* `{'type': 'price_cap', 'rate': 0.15, 'pitch': 'Fiyat tavanı getirerek enflasyonu %15 düşürmeyi ve halkın öfkesini kontrol altına almayı hedefliyoruz.'}`
- **`G03` Doğu Platosu** (`nvidia/nemotron-3.5-super-vl-120b-a12b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Topraksız nüfusun büyük çoğunluğu ve yüksek enflasyon, sosyal patlama riskini artırıyor. Hazineyi korumak için vergiyi artırırken, minimum ücreti biraz yükselterek halkı rahatlatmaya çalışmalıyım ve Ar-Ge payını artırarak uzun vadede rakiplere karşı gücümü pekiştirmeliyim.
  - *Meclis Konuşması:* Halkıma vaat ediyorum: adaleti sağlamak ve herkesin refahını artırmak için adım atıyoruz. Minimum maaşı yükselterek ve kirayi düşürerek topraksız vatandaşlarımı destekleyeceğiz, aynı zamanda geleceğimize yatırım yaparak adada güçlü bir yer edineceğiz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.1, 'pitch': 'Meclis sayın üyeleri, büyük hazine sahiplerinden küçük bir oranda vergiye giderek, topraksız halkımızın yaşam koşullarını iyileştirecek ve enflasyonu düşürecek kaynaklar oluşturabiliriz.'}`
- **`G04` Batı Körfezi** (`nvidia/nemotron-3.5-super-vl-120b-a12b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine ve nüfus artışı olumlu ama enflasyon ve topraksız oranı korkunç. Önce alım gücünü koruyacak kira ve ücret ayarlarıyla sosyal patlama riskini düşürmeliyim, ardından arge ile çağ atlaması yaparak rakiplere karşı kalıcı avantaj elde etmeliyim.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.1, 'pitch': 'Topraksız işçilerin yüzde yüzü yetmiş dört olduğu ve işsizlik yüzde yirmi olan bir ortamda minimum ücretin düzenlenmesi, işsizliği azaltır ve iç talepte artış sağlar. Bu sayede hem sosyal barış korunur hem de ekonomik aktivite canlanır.', 'public_statement': 'Meğer sayın meclis, enflasyonun yüzde yüzü yüzü yetmiş sekiz olduğu ve alım gücümüzün düşük olduğu bu dönemde, kira ve fiyatları biraz indirerek halkımızın nefes almasını sağlamalıyız. Arge yatırımlımızı artırarak çağ atlaması yapmalı ve topraksız vatandaşlarımıza iş imkanı sunmalıyız. Birlikte daha güçlü ve adil bir Batı Körfezi inşa edelim.'}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Topraksız nüfus oranını düşürmek ve halkımın refahını artırmak için G04 ile işbirliği yapmalıyım. 'debt_jubilee' yasası, topraksızların borç yükünü hafifletecek ve ekonomimizi güçlendirecek.
  - *Meclis Konuşması:* Saygıdeğer meclis üyeleri, halkımızın refahını artırmak ve topraksızların borç yükünü hafifletmek için 'debt_jubilee' yasasını destekliyorum. Bu yasa, ekonomimizi güçlendirecek ve sosyal adaleti sağlayacaktır.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `kartel`)
  - *İç Ses:* Rakiplerimizin hazinelerini ve topraklarını göz önünde bulundurarak, kendi hazinemizi ve teknolojimizi geliştirmeye odaklanmalıyız. Halkımızın öfkesini kontrol altında tutmak için ücretleri ve kiraları dengede tutmalı, aynı zamanda muhafızlarımızı güçlendirmeliyiz.
  - *Meclis Konuşması:* Ada ekonomisinde dengeli bir büyüme için, hem hazinemizi hem de halkımızın refahını korumalıyız. Teknolojik gelişmelere yatırım yaparken, sosyal adaleti de ihmal etmemeliyiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine kritik seviyede; G08'in AR-GE fonu teklifi bize nakit akışı sağlasa da uzun vadede teknolojik bağımlılık yaratır. Mevcut teknoloji seviyemiz (62) ile rekabet edebiliriz ama halkın öfkesini (0.16) ve işsizliği (%20) yönetmek için iç dinamiklere odaklanmalıyız.
  - *Meclis Konuşması:* Vatandaşlarımız, hazine zorlu ama halkımızı koruyacak kararlıyız. Ücretleri artırıyor, kira ve faizleri indiriyoruz. Borç yükü altındaki aileler nefes alacak. Bu yıl kendi ayaklarımızla dikileceğiz.
  - *Yasa Teklifi:* `{'type': 'debt_jubilee', 'rate': 0.3, 'pitch': "Topraksızların %74'ü ve işsizlik %20'de; borç affı sosyal patlamayı önleyecek ve iç talep canlanacaktır."}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Yüksek öfke ve düşük alım gücüyle halk ayaklanma eşiğinde; önce maaş ve kira düzeltmeleriyle barış sağlayıp, ardından zenginlik vergisi teklifiyle hazinemizi koruyacağım.
  - *Meclis Konuşması:* Vatandaşlar, bu yıl maaşlarınızı %15 artırıyor, kiraları düşürüyor ve fiyatları tutuyorum. Zenginlik vergisiyle toplanan her kuruş, sizin ekmeğinize ve barışınıza gelecek. Sabırınız için teşekkürler.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': "Ada Gini 0.58 ve enflasyon %178'de; ilk %10'un servetinin %15'i ile gıda yardımı ve maaş artışı finanse edilecek, öfkeyi %0.30 altına indireceğiz."}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Enflasyon karşısında hazinem eriyor, G10 ile teknoloji odaklı bir ittifak kurarak ar-ge açığımı kapatmalı ve topraksız nüfusumu verimli iş gücüne dönüştürmeliyim.
  - *Meclis Konuşması:* Kızıl Tepe olarak halkımızın refahını korumak adına teknolojik yatırımlarımızı artırıyor ve piyasadaki aşırı fiyat artışlarına karşı denetleyici bir tutum sergiliyoruz.
  - *Yasa Teklifi:* `{'type': 'price_cap', 'rate': 0.1, 'pitch': 'Enflasyonun halkımızın alım gücünü yok etmesini engellemek için temel ihtiyaç ürünlerinde tavan fiyat uygulamasına geçmeliyiz.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine çok zayıf, rakiplerin yanında eziliyorum. Topraksız nüfusum çok yüksek, bu yüzden asgari ücreti koruyup Ar-Ge'ye odaklanarak teknolojik sıçrama yapmalıyım.
  - *Meclis Konuşması:* Mavi Liman halkı, zorluklar içinde olsak da teknolojik gelişimimiz bizi özgürleştirecek. Enflasyonist baskılara karşı meclisi sağduyuya davet ediyorum.
  - *Yasa Teklifi:* `{'type': 'price_cap', 'rate': 0.1, 'pitch': 'Enflasyonun belini kırmak ve halkımızın alım gücünü korumak için temel gıda ürünlerinde tavan fiyat uygulamasına geçmeliyiz.'}`

### Tur 64 — Yıl 640
**Olaylar:**
- Yıl 600: 'min_wage' yasasının 100 yıllık hükmü sona erdi.
- Yıl 630: 'wealth_tax' yasasının 100 yıllık hükmü sona erdi.
**Yasa Oylaması:** `{'proposal': {'proposer': 'G02', 'type': 'min_wage', 'rate': 0.05, 'pitch': 'Yeni asgari ücretle işsizliği %5 düşürüp halkın yaşam standartlarını yükseltmeyi hedefliyoruz.'}, 'all_proposals_count': 7, 'yes_votes': 425, 'no_votes': 76, 'passed': True}`
**Gizli Arka Kapı DM'leri:**
- **G01 → G03:** Ortak Ar-Ge havuzuna katılma teklifinizi kabul ediyoruz; birlikte teknoloji seviyemizi %15 artırabiliriz.
- **G03 → G01:** Doğu Platosu'nda fiyat istikrarı sağlıyorum. G07 ve G10'un radikal hamlelerine karşı ortak bir denge noktası bulabiliriz. Sınır ticaretinde işbirliği teklifim var.
- **G04 → G05:** Teklifini kabul ediyorum. Bir sonraki turda debt_jubilee yasasını birlikte sunalım. Ancak bu süreçte muhafız bütçemi artıracağım, lütfen buna saygı göster.
- **G10 → G09:** Teknoloji paylaşımı teklifini kabul ediyorum, Mavi Liman'ın liman lojistik verilerini sizinle paylaşmaya hazırım.

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Teknolojiyi artırıp, halkın öfkesini düşürmek için G03 ile Ar-Ge ortaklığına girip, aynı zamanda ücretleri hafifçe artırmalıyım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın yaşam koşullarını iyileştirmek ve geleceğe güçlü bir teknoloji temeli atmak için ücret artışı ve borç affı gibi adımlar atıyoruz. Bu politikalar, hem öfkeyi azaltacak hem de ekonomik büyümeyi destekleyecek.
  - *Yasa Teklifi:* `{'type': 'debt_jubilee', 'rate': 0.2, 'pitch': 'Borç affı sayesinde halkın maddi yükünü hafifletecek, işsizlikle mücadeleye katkı sağlayacak ve uzun vadede üretkenliği artıracağız.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine ve teknolojiyi artırmalı, ama halkın öfkesini yükseltmemek için ücret ve kira artışlarını sınırlı tutacağım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, hazinemizi güçlendirmek ve teknolojimizi ilerletmek için sürdürülebilir bir büyüme planı uyguluyoruz. Ücret ve kira artışlarını kontrollü tutarak halkın refahını korurken, yeni asgari ücretle işsizliği azaltacağız. Birlikte daha güçlü bir ada geleceği inşa edeceğiz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.05, 'pitch': 'Yeni asgari ücretle işsizliği %5 düşürüp halkın yaşam standartlarını yükseltmeyi hedefliyoruz.'}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkımın %81'i topraksız ve öfke seviyesi kritik eşiğin (0.75) altında seyrediyor; bu boşluğu doldurmak için sosyal koruma ağını genişletmeliyim. Rakiplerden G07 ve G10 devrimci eğilimde, onları zayıflatmak için kendi iç istikrarımı ve halk desteğimi artırmalıyım.
  - *Meclis Konuşması:* Kıymetli meclis üyeleri, adalet ancak refahla mümkündür. Halkımızın büyük çoğunluğu topraksızdır ve öfke birikmektedir. Bugün önerdiğimiz asgari ücret güvencesi, sadece bir yasa değil, toplumsal barışın sigortasıdır. Fiyatları makul tutarak, ücretleri artırarak ve faizleri düşürerek halkımızın sofrasına bereket getireceğiz. Bu yolla hem iç istikrarı sağlamlaştırıyor hem de dış tehditlere karşı daha güçlü bir duruş sergilemiş oluyoruz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.0, 'pitch': 'Topraksız halkın alım gücünü korumak ve devrimci eğilimleri köreltmek için asgari ücret zeminini 100 yıl için güvence altına alıyoruz. Bu, toplumsal barışın temel taşıdır.'}`
- **`G04` Batı Körfezi** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* G05'in teklifi kısa vadede halkı sakinleştirir ama uzun vadede hazineyi zayıflatır; topraksız oranım %81 ve öfke 0.69 olduğu için isyan riski çok yüksek, bu yüzden borç şerifini kabul edip muhafız gücümü artırarak dengeyi koruyacağım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın %81'i topraksız ve öfke seviyemiz kritik eşiğin üzerinde. Borç şerifi yasası, sadece bir ekonomik araç değil, adalet ve istikrarın teminatıdır. Bu adımı atarak hem toplumsal barışı koruyacak hem de Batı Körfezi'nin ekonomik direncini güçlendireceğiz.
  - *Yasa Teklifi:* `{'type': 'debt_jubilee', 'rate': 0.5, 'pitch': "Topraksız halkımızın borç yükünü hafifletmek için %50'lik bir borç şerifi öneriyorum. Bu, toplumsal istikrarı sağlayacak ve üretim kapasitemizi koruyacaktır."}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `arge_yarisi`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerime karşı avantaj sağlamalıyım. Halkın öfkesini kontrol altında tutmak için ücretleri ve kiraları dengede tutmalıyım.
  - *Meclis Konuşması:* Demir Vadi olarak, adil bir ekonomi politikası izleyerek hem büyümemizi hem de halkımızın refahını sağlamaya devam edeceğiz. Teknoloji ve arazi yatırımlarımızla ada ekonomisine katkıda bulunmayı hedefliyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `arge_yarisi`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerimle rekabet edebilirim. Halkın öfkesini kontrol altında tutmak için ücretleri ve kiraları dengede tutmalıyım.
  - *Meclis Konuşması:* Bakır Sırtı olarak, adil bir ekonomi için çalışıyoruz. Ücret ve kira politikalarımızla halkın refahını korumaya devam edeceğiz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine 2027 KL ile zayıf, nüfusun %81'i topraksız ve işsizlik %30. Enflasyon %158'de reel ücretler eriyordu; fiyat takibi (price_cap) var ama yetersiz. Kendi grubumuzda ücret %62.8, kira %3 — bu seviyelerde işsizler aç kalıyor. Öncelik: reel kazancı korumak için min_wage getirip, zengin gruplardan wealth_tax ile kaynak toplayıp alt tabakaya transfer; muhafızı artırıp isyan riskini düşürmek.
  - *Meclis Konuşması:* Halkımız aç, kira yiyor, ekmek pahalı. Biz zenginlerin hazinelerini değil, adaletli bir paylaşımı istiyoruz. Min_wave getireceğiz, kira indirilecek, faiz düşürülecek. Kimse gecesi tok karnına yatsın diye mücadele edeceğiz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 85.0, 'pitch': "Sayın meclis üyeleri, ada genelinde enflasyon %158, alım gücü 250'e düştü. Topraksız nüfus %81, işsizlik %30. Mevcut price_cap yetmiyor; işçilerin ve işsizlerin açlıktan ölmemesi için asgari ücreti 85 KL'ye çekmek zorundayız. Bu, barış ve istikrar için en düşük maliyetlidir."}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine 4157 KL ve düşük toprakla uzun vadeli teknoloji avantajı ve nüfus büyümesi hedeflenmeli; mevcut price_cap altındaki düşük kira ve yüksek ücret yapısı korunarak sosyal barış sağlanmalı.
  - *Meclis Konuşması:* Vatandaşlarımızın alım gücünü korumak için mevcut fiyat takibini ve kira seviyelerini sürdürüyoruz; hazine fazlası araştırma ve kalkınmaya yönlendirilerek geleceğimizi güvence altına alıyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Nüfusun büyük çoğunluğu topraksız ve işsiz, bu yüzden isyan riskini azaltmak için ücretleri artırıp Ar-Ge'ye odaklanarak verimliliği yükseltmeliyim. Hazineyi korumak adına faizleri düşürerek sermaye akışını yerel üretime yönlendireceğim.
  - *Meclis Konuşması:* Kızıl Tepe olarak, adadaki enflasyonist baskıya karşı halkımızın refahını önceleyen adil bir ekonomik model öneriyoruz; büyüme, ancak işçinin karnı doyduğunda sürdürülebilir olur.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.12, 'pitch': 'Halkın alım gücünü korumak ve toplumsal barışı tesis etmek adına asgari ücretin yeniden düzenlenmesi şarttır.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine çok zayıf, G09 ile teknoloji paylaşımını kullanarak maliyetleri düşürüp Ar-Ge'ye odaklanmalıyım. Halkın öfkesini dindirmek için kira artışını durdurup üretim kapasitesini artıracak bir denge kurmalıyım.
  - *Meclis Konuşması:* Mavi Liman halkı, enflasyonun belini kırmak ve teknolojik bağımsızlığımızı kazanmak için üretim odaklı bir döneme giriyoruz. Sabrınız, refahımızın teminatıdır.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.05, 'pitch': 'Ada genelindeki aşırı sermaye birikimini dengelemek ve toplumsal huzuru sağlamak için servet vergisini yeniden yürürlüğe koymalıyız.'}`

### Tur 72 — Yıl 720
**Olaylar:**
- Yıl 660: 'price_cap' yasasının 100 yıllık hükmü sona erdi.
**Yasa Oylaması:** `{'proposal': {'proposer': 'G03', 'type': 'min_wage', 'rate': 0.4, 'pitch': "Topraksız halkımızın alım gücünü korumak ve isyan riskini azaltmak için asgari ücreti %62'ye yükseltiyoruz."}, 'all_proposals_count': 10, 'yes_votes': 563, 'no_votes': 67, 'passed': True}`
**Gizli Arka Kapı DM'leri:**
- **G03 → G01:** Teklifinizi kabul ediyorum. Ar-Ge havuzuna katılıyoruz; teknoloji artışından payımızı alacağız.
- **G05 → G04:** Borç affı yasası için birlikte hareket edelim. Muhafız sayısını artırarak güvenliği sağlarız.
- **G08 → G07:** Ortak acil gıda fonu ve muhafız paylaşımı için geçici ittifak öneriyorum; her iki grubumuz da düşük toprak ve yüksek öfke riski taşıyor.
- **G09 → G10:** Liman lojistik verilerini kabul ediyorum, karşılığında tarımsal verimlilik teknolojilerimi sizinle paylaşacağım.
- **G10 → G07:** G03'ün ekonomik hegemonyasını kırmak için ortak bir teknoloji ambargosu veya ticaret paktı kurabiliriz, ne dersiniz?

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazinemi korurken nüfusun %86'sını topraksız tutmanın getirdiği öfkeyi azaltmalı, işsizliği ve enflasyonu dengelemeliyim.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın refahını korumak için asgari ücreti artırıyor, kira düzenlemeleri yapıyor ve zenginlerimizden adil bir vergi alıyoruz. Bu adımlar, enflasyonu kontrol altına alırken toplumsal huzuru da güvenceye alacak.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin payını artırarak toplumsal dengeyi güçlendirecek, aynı zamanda kamu hizmetlerine daha fazla kaynak sağlayacağız.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Kaynaklarımız sınırlı; önce hazineyi koruyup halkın öfkesini azaltmalı, ardından teknolojiye yatırım yapmalıyım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın geçim sıkıntısı ve artan öfke göz önünde. Ücret artışı ve hafif kira indirimiyle yaşam standartlarını yükseltirken, yeni bir servet vergisiyle hazineyi güçlendireceğiz. Bu adımla hem adanın refahını koruyacak hem de geleceğe yatırım yapacağız.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.18, 'pitch': 'Zengin toplulukların hazineye katkısını artırarak toplumsal dengeyi güçlendireceğiz. Bu vergi, gelir eşitsizliğini azaltıp kamu hizmetlerini finanse edecek.'}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkımın %83'ü topraksız ve öfke seviyesi kritik eşiği aştı; bu koşullarda kemer sıkmak isyana davettir. G01'in Ar-Ge teklifini kabul ederek teknolojik üstünlüğümü korurken, ücretleri artırıp öfkeyi sakinleştirmeliyim.
  - *Meclis Konuşması:* Doğu Platosu'nun geleceği, halkımızın refahına bağlıdır. Bugün, topraksız vatandaşlarımızın yükünü hafifletmek ve adaleti sağlamak için asgari ücreti artırıyoruz. Teknolojik ilerlememizi ortak Ar-Ge ile sürdüreceğiz, ancak bu büyüme herkesi kapsayacak.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.62, 'pitch': "Topraksız halkımızın alım gücünü korumak ve isyan riskini azaltmak için asgari ücreti %62'ye yükseltiyoruz."}`
- **`G04` Batı Körfezi** (`nvidia/nemotron-3.5-super-vl-120b-a12b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Topraksız nüfusun büyük bir kısmı ve yüksek enflasyon, sosyal patlama riskini artırıyor. Önce iç istikrarlı bir zemin oluşturarak, sonra araştırma yatırımıyla teknik üstünlüğe kavuşmayı hedeflemeliyim.
  - *Meclis Konuşması:* Halkımızın refahı ve iç barış bizim için önceliktir. Adalede adil bir gelir dağıtımıyla birlikte geleceğe yönelik teknolojik gelişmeye adım atacağız.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.15, 'pitch': 'Topraksız işçilerin yaşam standartlarını korumak ve isyanı önlemek için minimum ücreti biraz artırmalıyız.'}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `sosyal_koruma`)
  - *İç Ses:* G04 ile ittifakı sürdürerek borç affı yasasını destekleyeceğim. Halkın öfkesini azaltmak için muhafız sayısını artırmalıyım.
  - *Meclis Konuşması:* Demir Vadi olarak, halkımızın refahını artırmak için borç affı yasasını destekliyoruz. Bu yasa, ekonomik dengemizi güçlendirecek ve halkımızın öfkesini azaltacaktır.
  - *Yasa Teklifi:* `{'type': 'debt_jubilee', 'rate': 0.15, 'pitch': 'Borç affı ile halkımızın yükünü hafifletmeliyiz. Bu, ekonomik istikrara katkı sağlayacaktır.'}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerimle rekabet edebilirim. Halkın öfkesini kontrol altında tutmak için ücretleri ve kiraları dengede tutmalıyım.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.1, 'pitch': 'Düşük ücretli işçilerimizin geçim şartlarını iyileştirmek için asgari ücretin artırılması gerekiyor.', 'public_statement': 'Grubumuzun refahını artırmak ve ada ekonomisine katkıda bulunmak için teknoloji ve toprak yatırımlarımızı artırıyoruz. Halkımızın refahını da göz ardı etmiyor, ücret ve kira politikalarımızı dengeli bir şekilde yönetiyoruz.'}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine 1800 KL ile çok zayıf, nüfusun %86'sı topraksız ve işsizlik %32. Öncelik insanları doyurmak ve barış sağlamak, sonra teknoloji ile üretim artırmak.
  - *Meclis Konuşması:* Vatandaşlar, hazinemiz 1800 KL'ye düştü, 61 topraksız kardeşimiz aç kalıyor. Bu yıl ücreti 90 KL'ye çıkarıyorum, kira ve fiyatları indiriyorum, faizi %8'e çekiyorum. Zenginlerden edeceğimiz servet vergisiyle herkese ekmek ve iş garantisi vereceğiz. Sabredin, kurtuluş yolu bu.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': "Hazine boş, halk aç. En zengin %10'dan bir miktar alıp topraksızlara iş yaratmak ve gıda dağıtmak için kullanacağız. Bu da onları korur."}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Topraksız nüfusun %86'sı ve %32 işsizlikle öfke 0.517'ye ulaştı; hazine 5915 KL ve 12 muhafızla hem acil gıda yardımı hem de koruma güçlerini genişletmek zorundayım, aksi takdirde isyan kaçınılmaz.
  - *Meclis Konuşması:* Vatandaşlarım, bu yıl öfke seviyemiz 0.517'ye çıktı ve halkımızın %86'sı topraksız. Bu mecliste G03 gibi devasa hazinelere %18 sermaye vergisi getirerek, her aileye haftalık 50 KL gıda cekı ve 10 yeni muhafız işbaşında tutacağız. Bu paket onaylanırsa Yıl 721'de öfke 0.40 altına inecek ve istihdam %5 artacak.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.18, 'pitch': "Hazine 5915 KL ve nüfus 122 iken zengin gruplardan (G03 51883 KL) %18 sermaye vergisi alarak elde edeceğimiz ~7000 KL'lik kaynakla topraksızlara gıda desteği ve ek muhafız finanse edeceğiz."}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* G10 ile teknoloji ittifakı kurarak ar-ge açığını kapatmalı ve topraksız nüfusun öfkesini dindirmek için ücret artışına gitmeliyim. Hazineyi korumak adına faizleri dengede tutup G03 gibi devlerle rekabet edebilecek bir teknolojik sıçrama planlıyorum.
  - *Meclis Konuşması:* Kızıl Tepe olarak, ada ekonomisindeki yüksek enflasyonun yarattığı baskıyı görüyoruz. Verimliliği artıracak teknolojik yatırımlara hız verirken, halkımızın refahını gözeten adil bir ücret politikasını meclisin onayına sunuyoruz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.12, 'pitch': 'Topraksız nüfusumuzun alım gücünü enflasyona karşı korumak ve toplumsal barışı sağlamak için asgari ücretin güncellenmesi şarttır.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkın %86'sının topraksız olması büyük bir risk, ancak G03 gibi devasa rakiplerle başa çıkmak için önce sermaye birikimimi artırmalıyım. Sosyal patlamayı önlemek adına ücretleri biraz iyileştirip teknolojiye odaklanarak verimliliği artıracağım.
  - *Meclis Konuşması:* Mavi Liman olarak verimliliği artıracak yatırımlara öncelik veriyoruz, ancak halkımızın refahı olmadan hiçbir kalkınma kalıcı olamaz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.15, 'pitch': 'Topraksız nüfusumuzun alım gücünü koruyarak iç pazarımızı canlandırmalı ve toplumsal huzursuzluğu minimize etmeliyiz.'}`

### Tur 80 — Yıl 800
**Yasa Oylaması:** `{'proposal': {'proposer': 'G01', 'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin payını artırarak devlet hazinesini güçlendirelim, bu sayede altyapı ve savunma harcamalarımızı sürdürebiliriz.'}, 'all_proposals_count': 8, 'yes_votes': 707, 'no_votes': 45, 'passed': True}`
**Gizli Arka Kapı DM'leri:**
- **G04 → G05:** Teklifini kabul ediyorum. Borç affı yasasını birlikte sunalım. Karşılığında muhafız bütçemizi artırarak ortak güvenliği sağlayalım ve G03'ün baskısını kırabiliriz.
- **G07 → G08:** Acil gıda fonu ve muhafız paylaşımı teklifiniz makul; ortak fon oluşturup nöbetçi muhafızlık yapabiliriz. Detaylar için özel görüşme teklif ediyorum.
- **G08 → G07:** Ortak R&D fonu kurup Çağ 5'e birlikte atlayalım; hazinelerimiz birleşince 17K KL civarında güçlü bir teknoloji bloğu oluruz.
- **G10 → G09:** Liman lojistik verilerini paylaşıyorum, tarımsal teknoloji transferini hemen başlatın.

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Teknolojiye ortak yatırım yapıp rekabet avantajı kazanmalı, aynı zamanda halkın öfkesini kontrol altında tutmalıyım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, ekonomimizi güçlendirmek ve geleceğe yatırım yapmak için zengin vergisini %15 oranında artırmayı öneriyorum. Bu adım, hem hazineyi dolduracak hem de teknolojiye daha fazla kaynak ayırmamıza olanak tanıyacak. Halkımızın refahını korurken, rekabette önde olacağız.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin payını artırarak devlet hazinesini güçlendirelim, bu sayede altyapı ve savunma harcamalarımızı sürdürebiliriz.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine ve nüfus az, toprağımız sınırlı; halkın öfkesi yüksek, bu yüzden vergi ve sosyal destek dengesini koruyarak isyan riskini azaltmalıyız.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın geçim sıkıntısını hafifletmek ve öfkesini dindirmek için asgari ücreti yükseltiyor, kira vergisini azaltıyoruz. Aynı zamanda %15 servet vergisiyle elde edilecek kaynakları eğitim ve sağlıkta kullanacağız. Birlikte daha istikrarlı bir gelecek inşa edeceğiz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': "Zenginlerin üzerindeki vergi oranını %15'e çıkararak toplumsal adaleti güçlendirelim, elde edilen gelirle işsizliği ve gıda fiyatlarını dengeleyelim."}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Toprak sahibi tek aile olarak halkın %91'i topraksız ve öfke eşiğinde; daha fazla sömürü isyana yol açar. Hazineyi korumak için vergi oranını artırmadan, teknolojiyi geliştirip halkın refahını kısmen artırarak ayakta kalmalıyım.
  - *Meclis Konuşması:* Sevgili Doğu Platosu halkı, yıllardır süren adaletsizliğe son veriyoruz. Bugün meclise sunduğumuz borç silme yasasıyla, sizi borç yükünden kurtaracak ve ücretlerinizi artıracağız. Topraklarımızı birlikte yöneteceğiz; kimse topraksız kalmayacak. Birlikte daha güçlüyüz.
  - *Yasa Teklifi:* `{'type': 'debt_jubilee', 'rate': 0.5, 'pitch': "Halkın %45'i işsiz ve borç altında eziliyor. Borç silme yasası, toplumsal öfkeyi azaltacak ve üretim kapasitesini geri getirecektir."}`
- **`G04` Batı Körfezi** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Toprak ve hazine açısından G03'ün gölgesindeyim; G05'in borç affı teklifini kabul edip ittifak kurmalıyım. Öfke yüksek, bu yüzden ücretleri artırarak halkı yatıştırırken, G07 ve G10 gibi devrimci gruplara karşı muhafızları güçlendirmeliyim.
  - *Meclis Konuşması:* Değerli meclis üyeleri, Batı Körfezi halkı açlık ve borç batağında. Gini katsayımız 0.75'e ulaşmış, adalet yerini baskıya bırakmıştır. Bugün burada, halkın yükünü hafifletmek için borç affı yasasını ve ücret artışını öneriyorum. Huzur, ancak adaletle mümkündür. Gelin, bu adayı birlikte kurtaralım.
  - *Yasa Teklifi:* `{'type': 'debt_jubilee', 'rate': 0.2, 'pitch': "Halkın %91'i topraksız ve işsizlik %45. Borç yükü altında ezilen halkı kurtarmak için acil bir borç affı şart. Bu, isyanı önlemenin ve ekonomik istikrarın tek yoludur."}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `arge_yarisi`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerime karşı güçlenmeliyim. Halkın öfkesini kontrol altında tutmak için ücretleri hafif artırıp, kiraları sabit tutacağım.
  - *Meclis Konuşması:* Demir Vadi olarak, ada ekonomisinde dengeli bir büyüme için teknolojiye yatırım yapıyoruz. Halkımızın refahını artırmak için ücretleri hafif yükseltirken, kiraları sabit tutarak istikrarı koruyacağız.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `arge_yarisi`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerime karşı avantaj sağlamalıyım. Halkın öfkesini dengede tutmak için ücretleri ve kiraları dikkatli ayarlamalıyım.
  - *Meclis Konuşması:* Bakır Sırtı olarak, adil bir ekonomi ve teknolojik ilerleme için çalışıyoruz. Halkımızın refahını artırmak ve adanın genel kalkınmasına katkıda bulunmak önceliğimizdir.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine ve nüfus dengesizliği kritik; topraksızların gıda ve kira baskısını azaltıp isyan riskini düşürmek için kira ve fiyat kontrolü öncelikli, teknoloji yatırımıyla uzun vadeli üretim artışı hedeflenmeli.
  - *Meclis Konuşması:* Vatandaşlarımızın ekmek ve kira derdine son vermeliyiz. Bu meclis bugün gıda ve konut fiyatlarına tavan çekecek, faizleri düşürecek ve her kuruşu teknolojiye ve toplumsal huzura ayıracak kararı alıyor.
  - *Yasa Teklifi:* `{'type': 'price_cap', 'rate': 0.15, 'pitch': "Enflasyon %238 seviyesinde ve halkın alım gücü 212'ye düşmüş; gıda ve kira fiyatlarına üst sınır getirmezsek öfke 0.62'den 0.80'e çıkacak ve isyan kaçınılmaz hale gelecek."}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine güçlü ama nüfusumun %91'i topraksız ve işsizlik %45; bu barut fıçısı. Teknoloji avantajımı (Çağ 4) koruyup R&D'ye yatırım yaparken, alt sınıfı susuz bırakmamak için asgari ücreti artırıp kira baskısını hafifletmeliyim.
  - *Meclis Konuşması:* Vatandaşlar, hazinemiz dolu ama sokaklar boş. Bu yıl asgari ücreti 8 Kura artırıyorum, kiraları 1 Kura indiriyorum ve faizi %10'a çekiyorum. Hazinenin %15'i yenilik laboratuvarlarına, %3'ü de mahalle bekçilerine gidiyor. Zenginlerimizden %8 servet vergisi alıp, işsiz kardeşlerimize gıda kuponu dağıtacağız. Barış ve ilerleme için bu paketi onaylamanızı istiyorum.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.08, 'pitch': "Ada Gini'si 0.75, ilk %10 kaynakların %53'ünü tutuyor. Toplu hazinenin %8'i yıllık bir servet vergisiyle toplanıp işsiz topraksızlara doğrudan nakit transferi ve gıda stampası olarak dağıtılsın; bu hem öfkeyi düşürür hem talep canlanır."}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Enflasyon karşısında hazinemi korumak için AR-GE'ye odaklanıp topraksız nüfusun öfkesini yönetmem gerekiyor, aksi takdirde G03 gibi rakiplerin gölgesinde eriyeceğim.
  - *Meclis Konuşması:* Kızıl Tepe olarak, üretim teknolojilerimize yatırım yaparak adanın geleceğini inşa ediyoruz; halkımızın refahı istikrarımızdır.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.1, 'pitch': 'Ada genelindeki aşırı servet birikimini dengeleyerek, topraksız ve işsiz kitlelerin sisteme olan güvenini tazelemeliyiz.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Nüfusun büyük çoğunluğu topraksız ve işsiz, bu yüzden iç huzursuzluğu dindirmek için ücretleri artırıp teknolojiye yatırım yaparak verimliliği yükseltmeliyim. G09'un teklifini kabul ederek tarımsal açığı kapatıp halkın öfkesini dindireceğim.
  - *Meclis Konuşması:* Mavi Liman halkı, bugün teknolojik bir atılım ve adil bir bölüşüm için yeni bir dönemi başlatıyoruz; refahı tabana yayacağız.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.08, 'pitch': 'Artan eşitsizliği dengelemek ve topraksız halkımıza kaynak sağlamak için devrimci bir servet vergisi uygulamalıyız.'}`

### Tur 88 — Yıl 880
**Olaylar:**
- Yıl 820: 'min_wage' yasasının 100 yıllık hükmü sona erdi.
**Yasa Oylaması:** `{'proposal': {'proposer': 'G03', 'type': 'min_wage', 'rate': 0.15, 'pitch': 'Topraksız kitleyi ayakta tutmak için asgari ücreti yükseltiyoruz; bu, isyanı değil istikrarı getirir.'}, 'all_proposals_count': 9, 'yes_votes': 844, 'no_votes': 15, 'passed': True}`
**Gizli Arka Kapı DM'leri:**
- **G02 → G01:** G01 ile ticari bir ortaklık kurarak kaynaklarımızı birleştirelim, karşılıklı savunma ve teknoloji paylaşımı öneriyorum.
- **G05 → G04:** Borç affı yasası teklifini destekliyorum. Muhafız bütçemizi artırarak adanın güvenliğini sağlayabiliriz.
- **G07 → G08:** Ortak R&D ilgi çekici ama benim teknolojim 157 ile zaten Çağ 5 eşiğinde; 7213 KL hazinemle tek başına atlayabilirim. Paylaşım oranınızı %50-%50 öneriyorsanız kabul, aksi takdirde tek yol devam.
- **G08 → G07:** Ortak acil gıda fonuna 5000 KL ve 5 muhafız ayırıyorum; nöbetçi muhafızlık rotası hazırlasın. Ayrıca G03'e karşı ortak savunma paktı teklif ediyorum.
- **G09 → G10:** Teknoloji transferini kabul ediyorum, liman lojistiği karşılığında tarımsal verimi artıracak verileri hemen paylaşın.
- **G10 → G08:** G03'ün toprak hegemonyasını kırmak için ortak bir fiyat sabitleme ve teknoloji paylaşım paktı kuralım.

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine yeterli ama nüfusun büyük kısmı topraksız; öfkeyi azaltmak ve işsizliği düşürmek için maaşları hafif artırıp, toprak politikası ve teknoloji yatırımlarını vurgulamalıyım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın yaşam koşullarını iyileştirmek için asgari ücreti artırıyoruz, kira artışını sınırlıyor ve zenginlerimizden %15'lik bir servet vergisi alıyoruz. Bu adımlar, öfkeyi azaltacak, işsizliği düşürecek ve gelecekteki teknoloji yatırımlarımızı güvence altına alacaktır.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin daha fazla vergi vermesi, toplumsal dengeyi güçlendirir ve kamu hizmetlerini finanse eder; bu, uzun vadede istikrar getirir.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Nüfusumun büyük kısmı topraksız ve işsizlik çok yüksek, öfke de yükseliyor; halkı tatmin edecek ama rakipleri zayıflatacak bir denge bulmalıyım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın yaşam koşullarını iyileştirmek ve adamızın geleceğini güvence altına almak için maaşları artırıyor, kiraları düşürüyoruz. Aynı zamanda zenginlerden alınan vergiyi artırarak toplumsal hizmetleri güçlendireceğiz. Birlikte daha adil ve güçlü bir gelecek inşa edeceğiz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': "Zenginlerin üzerindeki vergi oranını %15'e yükselterek toplumsal refahı artıracağız, elde edilen gelirle işsizliğe çözüm ve altyapı yatırımları yapılacak."}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkımın %94'ü topraksız ve öfke eşiğinde; rakiplerim devrim yaparken ben toprak dağıtımı ve ücret artışıyla isyanı önlemeliyim. Hazine derin, bu krizi sosyal korumayla atlatıp sadakat kazanacağım.
  - *Meclis Konuşması:* Doğu Platosu'nun halkı, adaletten yoksun bırakılamaz. Bugün topraksız kardeşlerimizin yükünü hafifletmek için ücretleri artırıyor, kiralara tavan koyuyoruz. Öfkenizi sükunete, isyanı güvene dönüştürüyoruz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.15, 'pitch': 'Topraksız kitleyi ayakta tutmak için asgari ücreti yükseltiyoruz; bu, isyanı değil istikrarı getirir.'}`
- **`G04` Batı Körfezi** (`nvidia/nemotron-3.5-super-vl-120b-a12b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Topraksız ve neredeyse bütün nüfusun eziyet çektiği bu durumda, önce halkı rahatlatıp isyanı önlemeli, sonra kazanımlarla strategik alanda ar-ge yapıp teknolojik geçiş sağlamalıyım. Zenginler üzerinden vergi artırarak sosyal bir yama oluşturabilir ve uzun vadede toprağa kavuşma planı çıkarabilirim.
  - *Meclis Konuşması:* Sayın vatandaşları, sizin zor günlerinizi duyarım ve çözüm üretmek için buradayım. Varlık vergisi üzerinden toplanacak kaynaklar, gıda desteği ve barınma çözümleri için kullanılacak. Birlikte daha adil bir Gelecek inşa edeceğiz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': "Meclis sayın üyeleri, varlık vergisi oranını %15'e çıkarıp toplanan fonu topraksız halkımızın gıda ve barınma ihtiyaçlarına ayırmak zorundayız. Bu sayede hem sosyal eşitsizliği azaltır hem de toplumsal barışı sağlayarak devrime karşı bir kalkan oluştururuz."}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `kartel`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerimle rekabet edebilirim. Halkın öfkesini kontrol altında tutmak için ücretleri ve kiraları düşük tutmalıyım.
  - *Meclis Konuşması:* Demir Vadi olarak, adanın güvenliği ve istikrarı için muhafız bütçesini artırmayı teklif ediyorum. Bu, tüm gruplar için faydalı olacak ve adanın refahını artıracaktır.
  - *Yasa Teklifi:* `{'type': 'property_guards', 'rate': 0.1, 'pitch': 'Ada güvenliği için muhafız bütçesini artırmalıyız. Bu, tüm gruplar için faydalı olacaktır.'}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Topraksız nüfusumuzun yüksek olması ve hazine büyümemizin yavaşlaması, acil önlemler gerektiriyor. Halkın öfkesini yatıştırmak için ücretleri artırmalı ve ar-ge yatırımlarımıza odaklanmalıyız.
  - *Meclis Konuşması:* Bakır Sırtı olarak, halkımızın refahını artırmak ve ada ekonomisine katkı sağlamak için minimum ücret yasasını destekliyoruz. Bu yasa, adil bir gelir dağılımı sağlayarak toplumsal barışı güçlendirecektir.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.15, 'pitch': 'Düşük ücretler halkımızın alım gücünü azaltıyor. Minimum ücret yasası ile yaşam standartlarını yükseltmeliyiz.'}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine 7213 KL ve nüfus 146 ile kişi başı 49 KL; toprak 13/100 ve işsizlik %68. G08'in ortak R&D teklifi 17K KL birikimle Çağ 5'e atlamayı vaat ediyor ama benim hazine payım düşük, teknoloji 157 ile zaten önde ve muhafız 11.3 yeterli. Mevcut öfke 0.55 ve ada öfke 0.754; kira %3 ve ücret 94.8 ile halkın alım gücü 209.4. Öncelik: işsizliği azaltmak için ücret artışı, kira sabit, faiz hafif artırıp hazine koruma, R&D payını %12 tutup tek başına Çağ 5 hedefi.
  - *Meclis Konuşması:* Vatandaşlarımızın %68'i işsiz ve topraksız. Bu yıl ücreti 5 birim artırarak işgücünü canlandıracağız, kira ve fiyatları sabit tutarak alım gücünü koruyacağız. Kendi hazinemizle Çağ 5 teknolojisine atlayıp yeni iş alanları yaratacağız; dışa bağımlı kalmayacağız.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine 24.846 KL ile güçlü pozisyondayız ancak nüfusumuzun %94'ü topraksız ve işsizlik %68. G07 ile ittifak kurarak ortak gıda fonu ve muhafız paylaşımıyla hem halkı sakinleştirip hem de G03'ün baskısına karşı dayanıklı bir blok oluşturacağız.
  - *Meclis Konuşması:* Vatandaşlarım, hazine’imizden 5000 KL’lik acil gıda fonu kuruyor ve kiraları 1 birim indiriyoruz. İşsizliği azaltmak için yeni atölyeler açılacak; fiyat hırsızlığına karşı %12’lik tavan getiriyoruz. Gümüş Dere ayakta duracak, kimse aç kalmayacak.
  - *Yasa Teklifi:* `{'type': 'price_cap', 'rate': 0.12, 'pitch': "Enflasyon %274 ve gıda harcaması %27'de; gıda ve temel tüketim mallarına %12 üst sınır getirmezsek halk ayaklanır. Bu geçici tedbirle alım gücünü koruyup isyan riskini azaltırız."}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Halkın %94'ünün topraksız olması büyük bir risk, ancak G10 ile teknoloji ortaklığı kurarak tarımsal verimliliği artırıp isyanı bastıracak kaynak yaratmalıyım.
  - *Meclis Konuşması:* Kızıl Tepe olarak, tarımsal teknolojide devrim yapacak yeni bir döneme giriyoruz; halkımızın refahı için hem üretimi artıracağız hem de ücretleri iyileştireceğiz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.12, 'pitch': 'Topraksız nüfusumuzun alım gücünü korumak ve sosyal huzursuzluğu engellemek için asgari ücreti güncelliyoruz.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkın %94'ünün topraksız olması büyük bir barut fıçısı, ancak G03 gibi devlerin topraklarını ele geçirmek için önce teknolojik üstünlüğü sağlamalıyım. Kıtlık ve enflasyon tavan yapmışken, halkı sakinleştirmek için asgari ücreti artırıp sermayeyi AR-GE'ye kaydıracağım.
  - *Meclis Konuşması:* Mavi Liman olarak, adaletsiz dağılımın yarattığı bu ekonomik çöküşü durdurmak için ücretleri iyileştiriyor ve kaynaklarımızı teknolojik inovasyona adıyoruz; refah tabana yayılmadıkça hiçbirimiz güvende değiliz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.25, 'pitch': 'Topraksız halkımızın alım gücünü korumak ve yaklaşan isyanı engellemek için asgari ücrette acil bir düzenleme şart.'}`

### Tur 96 — Yıl 960
**Olaylar:**
- Yıl 900: 'wealth_tax' yasasının 100 yıllık hükmü sona erdi.
**Yasa Oylaması:** `{'proposal': {'proposer': 'G03', 'type': 'debt_jubilee', 'rate': 0.4, 'pitch': "İşsizlik %67'ye, enflasyon %296'ya fırlamış durumda. Halkın borçlarının yarısını silerek alım gücünü canlandırmalı ve isyan eşiğini aşmamalıyız."}, 'all_proposals_count': 7, 'yes_votes': 945, 'no_votes': 7, 'passed': True}`
**Gizli Arka Kapı DM'leri:**
- **G01 → G02:** Ortaklık teklifini kabul ediyorum. Kaynaklarımızı birleştirip karşılıklı savunma ve teknoloji paylaşımı yapalım. Haftalık raporlamalar ve eşit kar dağılımı şartıyla ilerleyelim.
- **G04 → G07:** Devrimci duruşunuza saygı duyuyorum. G03'ün toprak gaspına karşı ortak bir cephe oluşturabiliriz. Halkın öfkesini yönetmek için birlikte hareket edelim.
- **G07 → G08:** Acil gıda fonuna 3000 KL ve 3 muhafız katkısı sağlayabiliriz; karşılığında G03'e karşı ortak istihbarat ve muhafız koordinasyonu teklif ediyoruz.
- **G08 → G07:** Teknoloji 520'deyim, 700'e birlikte çekip Çağ 6'ya atlayalım; ortak R&D havuzu kurup her tur 1500 KL ayırırsak 10 turda atlarız. Paylaşım oranları hazinelere göre: ben %57, sen %43.
- **G09 → G03:** G07 ve G10'un yükselişi hepimiz için tehdit, kaynaklarımızı birleştirip piyasayı domine etmeyi teklif ediyorum.
- **G10 → G09:** Liman lojistik hakları sizde, tarımsal veri paketini derhal gönderin. Birlikte G03'ün hakimiyetini kırabiliriz.

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `kartel`)
  - *İç Ses:* Kaynaklarımız az, ama G02 ile ortaklık kurarak hem savunma hem de teknoloji paylaşımını güçlendirebilir, halkın öfkesi artmasın diye ücret ve kira artırmazım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, G02 ile kurduğumuz stratejik ortaklık sayesinde savunmamızı güçlendirecek ve teknoloji seviyemizi yükselteceğiz. Aynı zamanda asgari ücreti %15 artırarak halkımızın yaşam standardını koruyacak, öfke ve isyan riskini azaltacağız. Bu adımlarla ada ekonomimizi sürdürülebilir bir büyüme yoluna taşıyacağız.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.15, 'pitch': 'Halkımızın temel ihtiyaçlarını karşılamak ve işsizliğin yarattığı öfkeyi azaltmak için asgari ücreti %15 artırmalıyız. Bu, tüketim gücünü yükseltir ve uzun vadede vergi tabanını genişletir.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Kaynaklarımız sınırlı, ama halkın öfkesi çok yüksek; önce yaşam standartlarını hafifçe iyileştirip isyanı önlemeliyiz.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın büyük bir kısmı topraksız ve işsiz; bu yüzden asgari ücreti yükselterek yaşam kalitesini artıracağız, kira ve faiz oranlarını sabit tutarak ekonomik istikrarı koruyacağız. Bu adımla isyan riskini azaltıp, uzun vadede gücümüzü pekiştireceğiz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.15, 'pitch': 'Halkımızın temel geçim güvencesi için asgari ücreti %15 artırarak işsizliği ve öfkeyi azaltacağız.'}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkımın %95'i topraksız ve öfke 0.88'e dayanmış durumda; bir isyan patlarsa 158 bin KL'min tamamını kaybederim. Bu yıl gelir kaynaklarını (ücret, kira, faiz) acilen düşürüp halkı yatıştırmalıyım, aksi halde G07 ve G10 gibi devrimci gruplar bizi yutar.
  - *Meclis Konuşması:* Değerli hemşehrilerimiz, Doğu Platosu'nun refahı sizin emeğinizle mümkündür. Son yıllardaki ekonomik dalgalanmaların acısını sizden çıkarmak istemiyoruz. Bu yıl ücretleri artırıyor, kiraları düşürüyor ve borç yükünüzü hafifletiyoruz. Birlikte hareket edersek, adalet ve istikrarı yeniden tesis edeceğiz.
  - *Yasa Teklifi:* `{'type': 'debt_jubilee', 'rate': 0.5, 'pitch': "İşsizlik %67'ye, enflasyon %296'ya fırlamış durumda. Halkın borçlarının yarısını silerek alım gücünü canlandırmalı ve isyan eşiğini aşmamalıyız."}`
- **`G04` Batı Körfezi** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkımın %95'i topraksız ve öfke eşiğinde; G03'ün devasa servetiyle rekabet edemem, bu yüzden halkı sakinleştirip G07 ve G10 gibi devrimci gruplarla ittifak kurarak mevcut düzeni sarsmalıyım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, Batı Körfezi halkı açlık ve borç batağında. G03'ün servet birikimi adalet değil, zulümdür. Borç affı yasasını onaylayarak halkımızın nefes almasını sağlayalım; aksi halde bu ada, öfkenin alevleri içinde yanacak.
  - *Yasa Teklifi:* `{'type': 'debt_jubilee', 'rate': 0.5, 'pitch': "Halkımızın %67'si işsiz ve borç altında eziliyor. Borç affı, ekonomik çarkı yeniden döndürmek ve isyanı önlemenin tek yoludur."}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Toprak edinmek ve teknolojiyi geliştirmek için kaynak biriktirmeliyim. Halkın öfkesini kontrol altında tutmak için ücretleri artırmayı düşünüyorum.
  - *Meclis Konuşması:* Demir Vadi olarak, halkımızın refahını artırmak ve teknolojik ilerlemeyi sağlamak için çaba gösteriyoruz. Ücret artışı ile halkımızın yaşam standartlarını iyileştirmeyi hedefliyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `arge_yarisi`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerime karşı güçlenmeliyim, ancak halkın öfkesini kontrol altında tutmak için ücretleri ve kiraları dengede tutmalıyım.
  - *Meclis Konuşması:* Bakır Sırtı olarak, adil bir ekonomi için çalışıyoruz. Ücret ve kira dengesi sağlayarak halkın refahını artırmayı hedefliyoruz. Teknoloji ve arazi yatırımlarımızla da ada ekonomisine katkıda bulunacağız.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine 25 bin KL ve sadece 14 toprakla teknolojik atılım (Tech 250) ve askeri güç (Muhafız 22) tek hayatimiz; gelirleri artırıp RD ve muhafıza yatırım yapmalı, sosyal patlamayı önlemek için asgari ücret korumasını sürdürmeliyiz.
  - *Meclis Konuşması:* Vatandaşlar, hazineimiz kısıtlı ama teknolojimiz ada standartlarının üzerinde. Bu yıl bütçenin %15'ini ar-geye, %5'ini muhafıza ayırarak uzun vadeli güvenliğimizi ve refahımızı sağlayacağız. Asgari ücret koruması devam edecek, kira ve faiz oranları mevcut seviyelerde tutulacak. Ortak acil gıda fonuna katkımızla ada barışına destek oluyoruz.
  - *Yasa Teklifi:* `{'type': 'NONE', 'rate': 0, 'pitch': ''}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `arge_yarisi`)
  - *İç Ses:* Hazine 32889 KL ve Teknoloji 520 ile Çağ 6'ya atlama eşiğindayım; R&D payını artırıp teknolojik üstünlüğü kilitleyeceğim. Nüfusun %95'i topraksız ve işsizlik %67 ile öfke 0.85'te; sosyal patlamayı önlemek için minimum ücrete zam yapıp kira artışını donduracağım.
  - *Meclis Konuşması:* Vatandaşlarım, bu yıl minimum ücreti 92 KL'ye çıkarıyor ve kira artışını donduruyoruz. Teknoloji bütçemizi %20'ye yükselterek Çağ 6'ya atlayacağız; bu atılım herkesin maaşına ve ekmeğine yansıyacaktır. Sabırınız için teşekkürler.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 92, 'pitch': "Enflasyon 296% ve alım gücü 225'te; minimum ücreti 92'ye çekmezsek topraksız %95'lük kitle ayaklanır. Bu zam gıda ihracat vergisiyle finanse edilecek, ihracatçılar (biz) hâlâ kâr eder."}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Son düzlüğe girerken devrimci grupların baskısı artıyor, halkın öfkesini dindirmek ve topraksız kitleyi sistemin içine çekmek için kira gelirlerinden fedakarlık ederek istikrarı korumalıyım.
  - *Meclis Konuşması:* Kızıl Tepe olarak, adanın refahını bireysel kazançların üzerinde tutuyoruz; borç yükünü hafifleterek herkes için daha adil bir gelecek inşa etme çağrısı yapıyoruz.
  - *Yasa Teklifi:* `{'type': 'debt_jubilee', 'rate': 0.1, 'pitch': 'Topraksız halkın üzerindeki ağır borç yükünü hafifleterek adadaki toplumsal patlamayı önlemeli ve üretim verimliliğini artırmalıyız.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Halkın %95'i topraksız ve işsizlik diz boyu, devrimci kimliğimi koruyarak G09 ile teknoloji işbirliğini hızlandırıp üretim kapasitemi artırmalıyım. G03'ün devasa servetine karşı 'wealth_tax' yasasını yeniden meclise getirerek halkın öfkesini sisteme yönlendirmeliyim.
  - *Meclis Konuşması:* Mavi Liman halkı, 100 yıllık sömürü düzeninin sonuna geldik. Teknoloji transferiyle üretimimizi artırırken, haksız kazanç sağlayan devasa servetlere karşı vergiyi tabana yayarak adil bir düzen kuracağız.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Ada ekonomisindeki adaletsiz uçurumu kapatmak ve işsiz kitlelerimize temel yaşam desteği sağlamak için servet vergisini tekrar yürürlüğe koymalıyız.'}`

### Tur 99 — Yıl 990
**Olaylar:**
- Yıl 980: 'min_wage' yasasının 100 yıllık hükmü sona erdi.
- Yıl 990 (BÜYÜK İSYAN #2): Halk ayaklandı! Eski baronlar ['G03', 'G10'] devrildi; ['G06', 'G04', 'G05'] Devrim Konseyi olarak yönetimi devraldı.
**Yasa Oylaması:** `{'proposal': {'proposer': 'G01', 'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin servetine %15 vergi getirerek devrim sonrası oluşan bütçe açığını kapatıp halkın temel ihtiyaçlarını finanse edeceğiz.'}, 'all_proposals_count': 10, 'yes_votes': 957, 'no_votes': 20, 'passed': True}`
**Gizli Arka Kapı DM'leri:**
- **G02 → G01:** Ortaklık teklifinizi memnuniyetle kabul ediyoruz. Kaynaklarımızı birleştirerek savunma ve teknoloji paylaşımını hemen başlatalım.
- **G03 → G07:** G09'un teklifini reddediyorum. Toprak ve hazine güvenliğimiz için G10 ile birlikte bağımsız bir blok oluşturmayı teklif ediyorum; karşılığında teknoloji transferi ve piyasa koruması sunabilirim.
- **G04 → G05:** Ortak bir toprak paylaşım anlaşması teklif ediyorum; güçlü bir altyapı kurarak diğer baronlara karşı dayanışma sağlayalım.
- **G07 → G04:** Devrim Konseyi'ne katkı sunmak istiyorum. Toprağım (14 birim) ve hazinem (36K KL) ortak reform havuzuna katılır. G03/G10 topraklarının dağıtımında adil pay talep ediyorum. Teknoloji havuzuna (G08 ile) yılda 2000 KL ayırabilirim. Birlikte Çağ 6'ya atlayalım.
- **G08 → G07:** G07, 3000 KL ve 3 muhafız teklifiniz kabul ediliyor. Karşılığında G03'ün hareketlerini izlemek ve gerektiğinde müdahale etmek için ortak bir komuta merkezi kuruyoruz. G04 ve G05 ile koordinasyon sağlayarak G03'ün topraksız nüfusunu harekete geçireceğiz.
- **G09 → G10:** Tarımsal verileri paylaşıyorum, G03'ün kalan varlıklarını bölüşmek için stratejik bir ittifak kuralım.
- **G10 → G06:** Eski baronların topraklarını adil bir şekilde dağıtmak ve enflasyonu dizginlemek için ortak bir servet vergisi tasarısı sunmalıyız.

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* İsyan sonrası halkın güvenini kazanmak için ücret artırıp kira düşürerek ekonomik baskıyı hafifletmeli, aynı zamanda vergiyle hazineyi güçlendirmeliyim.
  - *Meclis Konuşması:* Devrim Konseyi olarak, halkımızın yaşam koşullarını iyileştirmek için asgari ücreti 5 birim artırıyor, kira oranını 2 birim düşürüyoruz. Aynı zamanda zengin sınıfa %15 servet vergisi uygulayarak toplumsal dengeyi sağlayacağız.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin servetine %15 vergi getirerek devrim sonrası oluşan bütçe açığını kapatıp halkın temel ihtiyaçlarını finanse edeceğiz.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* İsyanı bastırmak için halkın öfkesini azaltmalı, aynı zamanda teknoloji ve savunma için G01 ile ortaklık kurmalıyım.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın öfkesi yükselmiş durumda. Bu yüzden asgari ücreti %5 artırıyor, kira artışını donduruyor ve zenginlerden %15 servet vergisi alıyoruz. Bu adımlarla hem halkımızın geçimini güvence altına alacak hem de geleceğe yatırım yapacağız.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin servetinden %15 vergi alarak halkın temel ihtiyaçlarını karşılayacak ve sosyal hizmetleri güçlendireceğiz.'}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `tekel`)
  - *İç Ses:* Devrim Konseyi'nin G06, G04 ve G05'ten oluşmasıyla G09'un teklifi artık bir ittifak değil, doğrudan bir yutma planı; toprağımı ve hazinemizi korumak için G07 ve G10 ile gizli bir denge kurmalıyım.
  - *Meclis Konuşması:* Sayın Konsey üyeleri, G03 olarak adaletin ve istikrarın yanında yer alıyoruz. Ancak toplumsal huzurun sağlanması, mülkiyet haklarının ve ekonomik özerkliğin korunmasıyla mümkündür. Teknolojik gelişim ve adil ticaret ilkeleriyle adanın refahını birlikte inşa etmeye hazırız.
  - *Yasa Teklifi:* `{'type': 'property_guards', 'rate': 0.15, 'pitch': 'Devrim sonrası belirsizlikte mülkiyet haklarının korunması, ada ekonomisinin istikrarı ve yatırımcı güveni için hayati önem taşımaktadır.'}`
- **`G04` Batı Körfezi** (`nvidia/nemotron-3.5-super-vl-120b-a12b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Topraksız ve halsiz bir durumdayız, ama Devrim Konseyi gücümüzle birlikte adanın kaynaklarını yeniden dağıtabiliriz. Önce halkı besleyip güveni kazanmalı, sonra rakiplerden toprak ve teknoloji ele geçirmeliyiz.
  - *Meclis Konuşması:* Halkımızın emeğiyle devrim kazandık; artık herkesin eşit haklara sahip olduğu, özgür ve refahlı bir ada inşa edeceğiz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.1, 'pitch': 'Ada üzerindeki eşitsizliği azaltmak ve topraksız halkımız için yeni yaşam alanları oluşturmak adına zenginlerden vergi almanın zamanı geldi.'}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `arge_yarisi`)
  - *İç Ses:* Devrim Konseyi'nin gücünü pekiştirmek için teknolojiye yatırım yapmalıyız. Halkın öfkesini yatıştırmak ve ekonomik istikrarı sağlamak önceliğimiz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.1, 'pitch': 'Zenginlerden alınacak vergi, halkın refahını artıracak ve adaleti sağlayacaktır.', 'public_statement': 'Devrim Konseyi olarak, adil bir ekonomi için çalışıyoruz. Zenginlerin servetinden alınacak vergi, halkın refahını artıracak ve ada genelinde dengeli bir büyüme sağlayacaktır. Bu yasa teklifi, adaleti ve istikrarı hedeflemektedir.'}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Devrim Konseyi'nin gücünü pekiştirmek için teknolojiye yatırım yapmalıyız. Halkın öfkesini yatıştırmak için ücretleri artırmak ve kiraları düşürmek gerekebilir.
  - *Meclis Konuşması:* Devrim Konseyi olarak, adil bir toplum inşa etmek için çalışıyoruz. Teknolojiye yatırım yaparak geleceğimizi güvence altına alacak, aynı zamanda halkın refahını artıracak politikalar uygulayacağız.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.2, 'pitch': 'Halkın alım gücünü artırmak ve öfkeyi azaltmak için asgari ücretin yükseltilmesi gereklidir.'}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* G03 ve G10 devrildi, Devrim Konseyi (G04, G05, G06) iktidarda. Biz (G07) konseyde değiliz ama toprağımız var. G04 ve G08 ittifak teklif ediyor; G04 toprak reformu, G08 teknoloji atılımı istiyor. Halkımız %95 topraksız, %74 işsiz, öfke 0.36 - ayaklanma eşiğinde. Öncelik: iç barışı korumak için maaş/kira iyileştirme ve yasa teklifi, ardından G04 ile stratejik ittifak kurarak konseyde yer almak.
  - *Meclis Konuşması:* Halkımız acı çekiyor: %95 topraksız, %74 işsiz, gıda maliyeti maaşın %32'si. Eski baronlar gitti ama mirasları kaldı. Ben maaşları %20 artırıyorum, kiraları indiriyorum, fiyatları düşürüyorum. Meclisten %15 servet vergisi istiyorum - hırsızlık birikimleri topraksızlara, teknolojiye, geleceğe dönsün. Devrim Konseyi'ne kapımız açık: toprağımız, paramız, beynimiz sizinle. Ama adalet şart.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': "Ada Gini 0.88, ilk %10 kaynakların %81'ini tutuyor. G03 ve G10 devrildi ama birikimleri hâlâ devasa. %15 servet vergisi ile bu birikimleri topluma, topraksızlara ve teknoloji havuzuna yönlendirebiliriz. Bu da adalet; bu da istikrar."}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `isyan_orgutle`)
  - *İç Ses:* Devrim Konseyi hakimiyetini pekiştirmek ve G03'ün direncini kırmak için ekonomik baskıyı artırıp, yoksul kesimi (kendi halkımız dahil) koruyarak meşruiyetimizi sağlamam gerekiyor. G07'nin teklifi stratejik bir fırsat.
  - *Meclis Konuşması:* Vatandaşlar, baronlar devrildi ama onlar arkalarında yığınlarca altın ve dolapları dolu ambarlar bıraktılar. Siz aç kalırken onlar lüks içinde yaşıyorlar. Bugün Devrim Konseyi olarak, hırsızlıkla biriktirilen bu servetin halkına iade edilmesi için 'Devrim Sermayesi Vergisi'ni meclise sunuyoruz. Bu vergiden toplanan her kuruş, topraksız kardeşlerimizin karnını doyuracak, barınacakları evleri ve çocukları için okulları yapacak. Eski dünya bitti, yeni dünya adaletle kurulacak!
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.25, 'pitch': "Devrim Konseyi olarak, hazine başına 20.000 KL'nin üzerindeki birikimlere %25lük bir devrim sermayesi vergisi öneriyoruz. Bu fonlar, açlık çeken halkımıza gıda dağıtımı, ücretsiz sağlık ve eğitim hizmetleri için kullanılacak. Eski düzenin zenginlikleri, yeni düzenin temellerini atmak için yeniden dağıtılmalıdır."}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Ada kaotik bir devrim sürecinden geçiyor, G03'ün çöküşü büyük bir güç boşluğu yarattı. G10 ile işbirliği yaparak teknolojik üstünlüğümü korurken, halkın öfkesini dindirmek için minimum ücreti artırarak devrimci konseyin gözüne girmeliyim.
  - *Meclis Konuşması:* Kızıl Tepe olarak, yeni Devrim Konseyi'nin adalet vizyonunu destekliyor ve halkın refahını artıracak adımları atmaya hazır olduğumuzu beyan ediyoruz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.25, 'pitch': 'Büyük İsyan sonrası toplumsal barışı sağlamak ve işsizliği azaltmak için asgari ücreti yeniden düzenlemeliyiz.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Devrim Konseyi'ndeki yerimi korumak için halkın öfkesini dindirmem ve G03 gibi eski baronların elindeki toprakları kamulaştıracak bir servet vergisiyle dengeyi sağlamam gerekiyor.
  - *Meclis Konuşması:* Mavi Liman olarak devrimci ilkelerimiz doğrultusunda, adaletsizliği bitirmek için servet dağılımını yeniden düzenleyecek adımları atıyoruz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.25, 'pitch': 'Topraksız kalan halkımızın refahını sağlamak ve aşırı birikimi dengelemek için servet vergisini zorunlu kılıyoruz.'}`

### Tur 100 — Yıl 1000
**Yasa Oylaması:** `{'proposal': {'proposer': 'G02', 'type': 'min_wage', 'rate': 0.05, 'pitch': 'İşsizliğin ve öfkenin azaltılması için asgari ücreti %5 artırıyoruz; bu, halkın alım gücünü yükseltir ve toplumsal istikrarı sağlar.'}, 'all_proposals_count': 10, 'yes_votes': 972, 'no_votes': 14, 'passed': True}`
**Gizli Arka Kapı DM'leri:**
- **G01 → G02:** Ortaklığımızı onaylıyoruz, savunma ve teknoloji paylaşımını hızlandırmak için kaynaklarımızı birleştirelim.
- **G02 → G01:** Güney Burnu'nuza geçici bir ticaret hattı açalım, karşılığında teknoloji paylaşımı ve savunma desteği verelim.
- **G03 → G09:** Doğu Platosu'nda istikrarı birlikte koruyalım. Devrimci gruplara karşı ortak duruş sergileyelim.
- **G04 → G07:** Teklifini kabul ediyorum. 14 birim toprağın ve 36K hazine katkınız, Batı Körfezi'ndeki topraksız halkın isyanını ortak bir yönetim projesine dönüştürmek için yeterli. G05 ve G06'yı da bu havuza davet edelim; G03'ün toprak tekeline karşı birleşik bir cephe oluş
- **G05 → G04:** Toprak paylaşım teklifini değerlendireceğim, ancak önce kendi konumumuzu güçlendirmeliyiz.
- **G06 → G07:** Toprak reformu ve enflasyonla mücadele için ortak bir servet vergisi politikası öneriyorum. Birlikte hareket edersek ada ekonomisini dengeleriz.
- **G07 → G10:** G08 ittifakımız yerinde; zenginlik vergisi teklifini ortak destekleyip G03'ün hazine baskısını engelleyelim. Oy birliğini sağlarsak her ikimiz de kazanıyoruz.
- **G10 → G09:** G03'ün tekelini kırmak için ittifak teklifini kabul ediyorum. İlk hamlemiz G03'ün topraklarını kamulaştırmak olsun.

- **`G01` Kuzey Fiyordu** (`openai/gpt-oss-120b` · Duruş: `kartel`)
  - *İç Ses:* Kaynaklarımızı güçlendirmek ve halkın öfkesini yatıştırmak için G02 ile iş birliğini pekiştirmeli, aynı zamanda vergi ve maaş politikalarıyla denge sağlamalıyız.
  - *Meclis Konuşması:* Değerli meclis üyeleri, halkımızın refahı için maaşları artırıyor, kira yükünü hafifletiyoruz. G02 ile stratejik ortaklığımız, savunmamızı güçlendirecek ve teknoloji alanında ilerlememizi hızlandıracak. Yeni servet vergisiyle hazinemizi büyütürken, adil bir dağılım sağlayacağız.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': 'Zenginlerin payını artırarak devlet hazinesini güçlendirecek, aynı zamanda toplumsal eşitsizliği azaltacağız.'}`
- **`G02` Güney Burnu** (`openai/gpt-oss-120b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Nüfusum düşük ve işsizlik çok yüksek, öfke yükseliyor; halkı memnun tutup rakipleri gölgelemeye çalışmalıyım.
  - *Meclis Konuşması:* Değerli vatandaşlar, yüksek işsizlik ve enflasyonla mücadele ediyoruz. Asgari ücreti %5 artırarak yaşam standartlarınızı yükseltmeyi ve kira ile faiz oranlarını dengelemeyi hedefliyoruz. Birlikte güçlü bir gelecek inşa edeceğiz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.05, 'pitch': 'İşsizliğin ve öfkenin azaltılması için asgari ücreti %5 artırıyoruz; bu, halkın alım gücünü yükseltir ve toplumsal istikrarı sağlar.'}`
- **`G03` Doğu Platosu** (`qwen/qwen3.8-27b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* 95 bin hazinemizle adaletin en zengin grubuyuz, ancak %95 topraksızlık ve %74 işsizlik halkı isyanın eşiğine getirdi; bu turda maliyeti düşük olan asgari ücret ve maaş zammı yaparak öfkeyi sakinleştirmeli, devrimci gruplarla ittifak kurmaktan kaçınmalıyım.
  - *Meclis Konuşması:* Doğu Platosu halkı, adadaki enflasyonist baskıyı görüyoruz. Hazine gücümüzü kullanarak asgari ücreti artırıyor ve kira yükünüzü hafifletmek için adımlar atıyoruz. İstikrar ve refah için birlikte çalışacağız.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.15, 'pitch': 'Yüksek enflasyon karşısında halkın alım gücünü korumak ve öfkeyi dindirmek için asgari ücreti %15 artıralım.'}`
- **`G04` Batı Körfezi** (`qwen/qwen3.8-27b` · Duruş: `isyan_orgutle`)
  - *İç Ses:* Toprağım yok, halkım topraksız ve öfke kritik seviyede; G07'nin toprak ve hazine teklifini kabul edip ortak bir devrimci blok oluşturmalıyım, aksi halde G03'ün toprak hakimiyeti bizi tamamen yutar.
  - *Meclis Konuşması:* Değerli meclis üyeleri, Batı Körfezi'nin halkı açlık ve borç batağında. Gini katsayımız 0.90'a ulaşmış, bu bir kriz değil, bir felakettir. G07 grubunun toprak ve hazine katkısıyla başlatacağımız ortak reform havuzu, topraksız halkımıza umut verecektir. Borç silme yasasını acilen oylamaya sunuyorum; çünkü halkın öfkesi artık bastırılamaz boyuttadır. Birlikte hareket etmezsek, ada bizi yutacaktır.
  - *Yasa Teklifi:* `{'type': 'debt_jubilee', 'rate': 0.5, 'pitch': "Halkın %74'ü işsiz, %95'i topraksız. Borçların silinmesi, enflasyonun yarattığı acıyı hafifletmenin ve toplumsal barışı sağlamanın tek yoludur. Bu, sadece bir ekonomik karar değil, adalet meselesidir."}`
- **`G05` Demir Vadi** (`command-a-03-2025` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Toprak ve teknoloji yatırımlarımı artırarak rakiplerime karşı güçlenmeliyim, ancak halkın öfkesini dengelemek için ücretleri ve sosyal korumayı da ihmal etmemeliyim.
  - *Meclis Konuşması:* Demir Vadi olarak, halkımızın refahını ve güvenliğini öncelikli görüyoruz. Toprak ve teknoloji yatırımlarımızla birlikte, sosyal korumayı da güçlendirerek adil bir ekonomi oluşturmayı hedefliyoruz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.15, 'pitch': 'Halkın alım gücünü artırmak ve sosyal barışı korumak için asgari ücretin yükseltilmesi gerekiyor.'}`
- **`G06` Bakır Sırtı** (`command-a-03-2025` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Topraksız nüfusumuzu azaltmak ve ekonomimizi güçlendirmek için acil toprak reformu ve yatırımlara odaklanmalıyız. Rakiplerimizin toprak ve teknoloji üstünlüğünü kırmak için stratejik ittifaklar kurmalıyız.
  - *Meclis Konuşması:* Değerli meclis üyeleri, ada ekonomisinin dengelenmesi için servet vergisinin acil olarak uygulanması gerekmektedir. Bu sayede toprak ve kaynakların daha adil dağıtılması, enflasyonun kontrol altına alınması ve toplumumuzun refahının artırılması mümkün olacaktır. Ortak bir geleceği inşa etmek için birlikte hareket etmeliyiz.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.1, 'pitch': 'Servet vergisi, toprak ve kaynak dağılımını adil hale getirerek enflasyonu kontrol altına alacak ve toplumumuzun refahını artıracaktır.'}`
- **`G07` Zümrüt Havza** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* G08 ile ittifak sağlamlaştı; 3000 KL ve 3 muhafız gelince hazine 41672, muhafız 25 oldu. Şimdi G10 ve G03'i bir arada tutarak zenginlik vergisi teklifini geçirtip, devrim grubu içindeki dengesizliği kırıp kendi liderliğimi pekiştireceğim.
  - *Meclis Konuşması:* Değerli meclis üyeleri, G08 ile imzaladığımız güvenlik paketi hazinemizi 41 bin KL'ye çıkardı. Şimdi asıl sorun: ada Gini 0.90, enflasyon 314%, 200 vatandaşımız topraksız. Bu tablo 'devrim' etiketimizi boş bir laf yapar. %15 zenginlik vergisi teklif ediyorum; geliri tamamen topraksızlara arazi ve gıda kuponuna ayırarak öfkeyi 0.5 altına indireceğiz. Oyunuz adalet için, istikrar için olsun.
  - *Yasa Teklifi:* `{'type': 'wealth_tax', 'rate': 0.15, 'pitch': "Ada Gini 0.90 ve ilk %10 %85 malikane sahibi; 314% enflasyonda halkın alım gücü 250'e düştü. %15 zenginlik vergisiyle hazineyi şişirmeden 200 topraksıza arazi dağıtım fonu ve gıda alt limiti yaratıyoruz; bu da isyan riskini %0.5 altına çeker."}`
- **`G08` Gümüş Dere** (`nvidia/nemotron-3-ultra-550b-a55b` · Duruş: `sosyal_koruma`)
  - *İç Ses:* Hazine 35 bin KL ve sadece 8 toprağa sahipken nüfusumun %95'i topraksız ve işsizlik %74; enflasyon %314 ile alım gücü çökmüş. Mevcut kira ve faiz oranları halkı açlığa sürüklerken öfke 0.53'te isyan eşiğinde. Devrim Konseyi üyesi olarak ilk önceliğim açlığı kırmak ve isyanı önlemek, sonra da teknoloji ve topraksızları istihdam edecek yapıya geçmek.
  - *Meclis Konuşması:* Vatandaşlar, hazine parası boşta dururken siz aç kalıyorsunuz. Bu yıl ücreti 107'den 187'ye çıkarıyorum, kirayı 3'ten 1'e indiriyorum, faizi %5'ten %3'e çekiyorum. Markup'ı 0.90'dan 0.85'e düşürerek market raflarını dolu tutuyorum. Muhafız bütçesini %2'ye indirip o parayı size nakit yardım olarak dağıtıyorum. Devrim Konseyi olarak ilk görevimiz: kimse bu gece karnı acıkmayacak. Yarın teknoloji ve topraksız istihdamı planlarız, bugün hayatta kalırız.
  - *Yasa Teklifi:* `{'type': 'price_cap', 'rate': 0.15, 'pitch': "Enflasyon %314, alım gücü 250. Halk ekmek bulamıyor. Temel gıda ve kira fiyatlarına %15 alt sınır koyarak (price_cap) açlığı anında kırıp isyan riskini %0.53'ten %0.20'ye çekelim. Bu acil bir hayatta kalma meselesi."}`
- **`G09` Kızıl Tepe** (`gemini-3.1-flash-lite` · Duruş: `arge_yarisi`)
  - *İç Ses:* Ada ekonomisi hiperenflasyonun eşiğinde ve halkım topraksızlık nedeniyle çok öfkeli, bu yüzden kaynaklarımı teknolojiye yatırarak verimliliği artırıp bir sonraki turda toprak alımına odaklanmalıyım.
  - *Meclis Konuşması:* Kızıl Tepe olarak, enflasyon karşısında ezilen vatandaşlarımızın refahını artırmak ve teknolojik üstünlüğümüzü sağlamlaştırmak için adil bir ekonomik dönüşüm başlatıyoruz.
  - *Yasa Teklifi:* `{'type': 'min_wage', 'rate': 0.1, 'pitch': 'Halkın alım gücünü korumak ve toplumsal barışı sağlamak adına asgari ücret düzenlemesi kaçınılmazdır.'}`
- **`G10` Mavi Liman** (`gemini-3.1-flash-lite` · Duruş: `isyan_orgutle`)
  - *İç Ses:* G03'ün devasa topraklarını ve servetini yağmalamak için G09 ile geçici bir ittifak kurup, devrimci grupları kendi safımda konsolide etmeliyim. Enflasyon çok yüksek, bu yüzden faizleri artırarak sermayeyi korumalı ve teknolojime odaklanmalıyım.
  - *Meclis Konuşması:* Mavi Liman olarak, adaletsiz toprak dağılımına ve hiperenflasyona dur diyoruz; devrimci kardeşlerimizle birlikte bu ekonomik çöküşü bitirecek yeni bir düzen kuracağız.
  - *Yasa Teklifi:* `{'type': 'price_cap', 'rate': 0.15, 'pitch': 'Enflasyon karşısında halkın temel gıdaya erişimini garanti altına almak için fiyat sınırlaması getirilmesi şart.'}`
