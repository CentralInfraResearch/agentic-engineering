# Evidenciakapuval szabályozott agentikus mérnöki munka: négy megfigyeléses eset

**Munkakézirat v0.17 · 2026-12-21**
**Tulajdonosi megerősítésre javasolt szerző:** Sinkó Gábor Zoltán (a `CITATION.cff` alapján; megerősítés függőben)
**Állítás:** CIR-05-C001 — proposed  
**Vizsgálati terv:** négy körülhatárolt mérnöki folyamatmegfigyelés; nem kontrollált összehasonlítás
**Státusz:** draft; szakmai lektorálás még nem történt

## Absztrakt

Ez a tanulmány négy körülhatárolt CentralInfraResearch mérnöki folyamatmegfigyelést ismertet. A CASE-001 integritáskapuról, a CASE-002 függőség rögzítéséről, a CASE-003 repository-governance-ról, a CASE-004 pedig egy tesztenkénti függőségzárási prototípus fejlesztéséről és szintetikus megvalósíthatósági vizsgálatáról szól. A CASE-004-et a fejlesztés előtt feladatként rögzítették, de a kvalitatív eseménykódolást külön nem preregisztrálták. A rekordok tesztelési hiányokat, specifikációs és reprezentációs problémákat, evidenciakezelési és megfigyelési csatornahibákat, eljárási eltéréseket és dokumentációs korrekciókat őriznek meg.

A dokumentumok korlátozott, leíró következtetést támasztanak alá: kiválasztott feladat-, kód-, review-, CI-, korrekciós és tulajdonosi döntési események repository-evidenciához kapcsolhatók, miközben egyes attribúciós és interakciós részletek résztvevői beszámolókon alapulnak. A CASE-004 körülhatárolt megvalósíthatósági próbájának első teljességi feltétele nem teljesült: az óraleolvasások sikeresek voltak, miközben a kiválasztott syscall-nyom üres maradt. Ez nem újrafelhasználási vagy hatásossági eredmény. Az esetek nem bizonyítják, hogy a külső kritériumrögzítés vagy a keresztellenőrzés jobb eredményt okozott, hogy az egyik modell felülmúlja a másikat, vagy hogy a folyamat általánosítható. Az öt kutatási szálat érintő későbbi munkacsomag külön szerepel, és nem kapott külön előzetes regisztrációt. A CIR-05-C001 továbbra is proposed. Megerősítő eredmény nincs.

## 1. Bevezetés

A hosszú mérnöki feladatok követelményeket, implementációs döntéseket, evidenciát és elfogadást osztanak el emberek, eszközök és revíziók között. Gyakorlati kérdés, hogy a feladatokat, elfogadási kritériumokat, kódváltozásokat, validációt, review-t, korrekciókat és tulajdonosi döntéseket összekapcsoló, ügynöktől független rekord javíthatja-e a mérnöki munka következetességét és ellenőrizhetőségét hosszabb időtávon.

Ez a tanulmány a CentralInfraResearch (CIR) projekt négy mérnöki folyamatmegfigyelését vizsgálja. A CASE-001–003 a szokásos repository-munkából alakult ki; a CASE-004 egy szintetikus implementációs és megvalósíthatósági feladatot követ. Az első háromban külső feladatleírás és elfogadási kritérium, verziózott repository-változás, automatizált CI, kritikai review és külön tulajdonosi döntés szerepelt. A CASE-004 issue-ja szintetikus implementációra korlátozta a feladatot, és review-ig megtiltotta a jelölt vizsgálatát. A munkát B környezetben kézzel koordinálták. A résztvevők ismerték a CentralInfraCore (CIC) fogalmi hátterét, és egymás munkájára építettek.

Az esetek nem kontrollált összehasonlításra készültek. A CASE-001 retrospektív dokumentáció; a CASE-002 és CASE-003 prospektív regisztrációjú. A CASE-004 implementációs feladatát a munka előtt nyitották meg, de a kvalitatív kódolása retrospektív, a protokollelfogadás státusza pedig vitatott a forrásrekordokban. Folyamat- és evidenciamegfigyeléseket adnak, nem kezelési hatásbecslést.

### Kutatási kérdés

**Hogyan működik a külső feladatrögzítés, az elfogadási kritériumok, a verziózott evidencia, az ügynökök közötti review és a külön tulajdonosi döntés rutinszerű mérnöki munkában, és milyen korrekciós események ellenőrizhetők az így létrejött rekordokból?**

A tágabb CIR-05-C001 állítás azt kérdezi, hogy a tudás és elfogadási kritériumok ügynöktől független rögzítése javítja-e a hosszú távú mérnöki következetességet. A négy megfigyelés erre az oksági kérdésre nem válaszol. Az állítás proposed marad, és a tanulmány nem közöl megerősítő eredményt.

## 2. Kapcsolódó munkák

A korábbi vizsgálatok eltérő egységeket, beavatkozásokat és kimeneteket elemeznek.

A [METR randomizált vizsgálata](https://arxiv.org/abs/2507.09089v2) 16 tapasztalt nyílt forrású fejlesztő 246 repository-feladatában véletlenszerűen engedélyezte vagy tiltotta a 2025 eleji AI-eszközöket, és a feladatvégzési időt mérte. Megfigyelési egysége a fejlesztő-feladat, beavatkozása az eszköz elérhetősége. A [METR 2026. februári módszertani frissítése](https://metr.org/blog/2026-02-24-uplift-update/) szerint egy későbbi, nagyobb kísérlet megbízhatatlan jelzést adott, mert a fejlesztők egyre gyakrabban utasították vissza az AI nélküli munkát igénylő feladatokat. A frissítés a későbbi eredményt annak tervéhez és eszközidőszakához köti, nem érvényteleníti a korábbi vizsgálatot. Egyik munka sem értékeli az itt dokumentált, többfázisú, kézzel koordinált folyamatot külső elfogadási kritériumokkal, ügynökök közötti implementációval és review-val, repository-CI-evidenciával, valamint külön tulajdonosi döntésekkel.

Az ESEM 2026 longitudinális tanulmánya 103 repository 669 fejlesztőjét követi, 11 viselkedési metrikát vizsgál, és különbségek különbsége módszert alkalmaz 228 kontrollfejlesztővel. Nem talált bizonyítékot arra, hogy az AI-ügynökök alkalmazásával csökkent volna a produktív kódolási erőfeszítés; a dokumentációs és tesztelési aktivitás nőtt, a review gyorsabbá, kevésbé részletessé és megengedőbbé vált, de hasonló minták a kontrollrepositorykban is megjelentek ([Hamza, Siemon és Awan, 2026](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.67)). Egysége a fejlesztői viselkedés a repositoryszintű bevezetés előtt és után, nem az egyedi hibafelismerési esemény vagy kézzel koordinált, ügynökök közötti eset.

A [CodeAgent](https://aclanthology.org/2024.emnlp-main.632/) automatizált, többügynökös kódreview-rendszert értékel olyan feladatokon, mint a változás és üzenet ellentmondása, sebezhetőség-bevezetés, stílus és javítási javaslat. A CIR-05 ezzel szemben ember által irányított mérnöki ciklusokat rögzít, amelyekben az AI-szerepek specifikáció, implementáció, review és korrekció között váltanak, CI- és tulajdonosi kapukkal.

Ezek releváns kontextust adnak, de egységük, beavatkozásuk és kimenetük eltér. A tanulmány nem állítja, hogy a CIR-munkafolyamat jobb lenne az említett megközelítéseknél.

### A szervezeti memória és az ügynökkontextus-vizsgálatok szűkítik a tág állításokat

A szervezeti tudás külső megőrzése régi kutatási terület. Walsh és Ungson a szervezeti memóriát a szervezet múltjából megőrzött, jelenlegi döntésekhez visszakereshető információként modellezi, tárolási helyekkel, valamint megszerzési, megőrzési és visszakeresési folyamatokkal (1991, [DOI 10.5465/AMR.1991.4278992](https://doi.org/10.5465/AMR.1991.4278992)). Nevo és Wand a szervezeti memória információs rendszereit a transzaktív memóriával kapcsolja össze; kiemelik azokat a címtárakat, amelyek segítenek a tagoknak megtalálni a megosztott tudást (2005, [DOI 10.1016/j.dss.2004.03.002](https://doi.org/10.1016/j.dss.2004.03.002)). A ScienceDirect rekordja és absztraktja hozzáférhető volt, a teljes cikket azonban ebben az áttekintésben nem sikerült visszanyerni. Ezek a munkák kizárják a külső szervezeti memória önmagában vett újdonságát.

A kódoló ügynökökről szóló újabb empirikus eredmények vegyesek és feladatfüggők. A METR tapasztalt nyílt forráskódú fejlesztőkön, ismerős repositorykban végzett randomizált vizsgálata szerint a 2025 eleji AI-eszközök az adott környezetben növelték a feladat-befejezési időt; ez nem teszteli közvetlenül a Factory elfogadási- és evidencia-életciklusát (Becker és mtsai, 2025, [arXiv:2507.09089v2](https://arxiv.org/abs/2507.09089v2)). Az AGENTS.md-vizsgálat repositoryszintű utasításfájlokat elemez, és azt találja, hogy a repositorykontextus-fájlok általában nem javították a feladatsikert, és átlagosan több mint 20%-kal növelték az inference-költséget, miközben változott a feltárás és tesztelés módja (Gloaguen és mtsai, 2026, [arXiv:2602.11988v3](https://arxiv.org/abs/2602.11988v3)). Ez közvetlen ellenpélda arra az egyszerű állításra, hogy a tartós repositorykontextus hozzáadása szükségképpen javítja az ügynökök eredményeit.

Az ESEM 2026 megfigyeléses vizsgálata 103 repository 669 fejlesztőjét és 11 metrikát elemez; a különbségek különbsége módszerhez 228 kontrollfejlesztő adatait használja olyan repositorykból, ahol nem volt agentaktivitás; a vizsgált környezetben nem talált produktív erőfeszítés-csökkenésre utaló bizonyítékot, és változásokat figyelt meg a dokumentációs/tesztelési aktivitásban (Hamza és mtsai, 2026, [DOI 10.4230/LIPIcs.ESEM.2026.67](https://doi.org/10.4230/LIPIcs.ESEM.2026.67)). Populációja és kimenetei eltérnek a gondosan kiválasztott mérnöki esetsorozattól. A CIR-05 szűk kérdése ezért leíró: hogyan kerül külső formába, és hogyan marad összekapcsolva a feladatállapot, az elfogadási feltétel, a review-döntés és az evidencia a végrehajtó váltásakor. A 84 rekordos rekonstrukció nem bizonyítja a populáció teljességét, oksági hatást, termelékenységet vagy az egyszerűbb utasításokkal szembeni fölényt; a szelekció és a hiányos ráfordítási mezők lényeges korlátok.


### Gap-closure megállapítás: a tartós ügynökmemóriának és a módszertani keretnek már vannak közeli versenytársai

Két új preprint érdemben szűkíti a lehetséges hozzájárulást. Díaz, Pérez és Gil-Borrás nyolcelemű agentikus mérnöki módszertani keretet javasol, amely kifejezetten tartalmaz tartós közös tudást, végrehajtható és normatív specifikációkat, strukturált konzultációt, evidenciaalapú elfogadást és fokozatos autonómiát. Repository-bányászati vizsgálatuk az AIDev 116 211 repositoryjából 5 435-öt elemez; legalább egy mechanizmust a súlyozott populáció 21,7%-ában (a legláthatóbb rétegben 65,3%-ban) találnak, míg a többmechanizmusos összeállítás ritka. A vizsgálat döntő korlátja, hogy nem méri, javítja-e a keret a kimeneteket (arXiv:2609.32014v1, 2–6. §, [teljes preprint](https://arxiv.org/abs/2609.32014v1)). Ez közeli fogalmi versenytárs, így „az első evidencia-kapuval szabályozott agentikus mérnöki keret” állítás nem tartható; az ő megfigyeléses elterjedtségi kérdésük viszont eltér ettől az esettanulmánytól.

Zhang és munkatársai MemoSync rendszere közvetlen empirikus ellenpélda arra, hogy a közösen kezelt tartós memória ne befolyásolhatná a kódolási eredményeket. 132 résztvevővel, két hasonló full-stack projekten és négy munkamenetben végzett csoportközi vizsgálatukban a MemoSync résztvevői szignifikánsan jobb feladatteljesítményt értek el az automatikus memória és a statikus fájl alapú kontrollnál; az egyhetes terepi bevezetésben kilenc fejlesztő vett részt (arXiv:2611.24165v1, 4–8. §, [teljes preprint](https://arxiv.org/abs/2611.24165v1)). A szerzők jelzik, hogy a projektek technológiai környezete hasonló volt, ezért a nagyon eltérő projektek közötti káros tudásátvitel még vizsgálatlan; a teljes rendszer összevetése az egyes mechanizmusok hatását sem különíti el. A MemoSync memória-együttkezelést és feladatteljesítményt mér, nem a feladatállapot, elfogadási kritérium, review-döntés, CI-evidencia és tulajdonosi elfogadás összekapcsolt életciklusát végrehajtóváltásokon át. A CIR-05 fennmaradó hozzájárulása ezért az újraépített esetek e konkrét életciklusának leírására korlátozandó; prospektív kontrollált vizsgálat nélkül nincs alap hatékonysági, termelékenységi vagy újdonsági állításhoz. Mindkét forrás az itt ellenőrzött változatban arXiv-preprint, nem lektorált eredményként kezeljük.

## 3. Módszer és vizsgálati terv

### 3.1 Esetek és munkafolyamat

A megfigyelési egység egy mérnöki feladat és annak dokumentált eseménysora. A CASE-002 öt témarepositoryban valósult meg, de a repositoryk közös feladatot, implementációt és teszteket használtak; telepítési példányok, nem öt független eset. A CASE-004 egysége a szintetikus implementációs/megvalósíthatósági munkacsomag és annak rögzített revíziói, kontrolljai; nem jelölt teszt vagy projektmérés.

A megfigyelt folyamat:

**specifikáció → implementáció → evidencia → review → korrekció → újravalidálás → tulajdonosi döntés**

Ez a munkafolyamat leírása, nem oksági modell. A review-findingot nem kezeltük igazolt implementációs hibaként, amíg evidencia nem jellemezte. A hiányzó teszt, az elérhetetlen megfigyelés, a kódhiba és a dokumentációs hiba külön eseménytípus.

### 3.2 Evidencia és attribúció

A commitok, rögzített forrásfájlok, CI-rekordok, teszteredmények és verziózott esetdokumentumok konkrét állításokat támasztanak alá revíziókról és naplózott futásokról. A beszélgetési rekordok és tulajdonosi döntési rekordok az interakciótörténet és szerepkiosztás egyes elemeit támasztják alá. Ezek önmagukban nem bizonyítják az oksági hozzájárulást vagy a független tudományos érvényességet. Ha az eredet vagy felelősség nem bizonyított, az attribúció bizonytalan marad.

Az esetdokumentumok és forrásrevíziók a hivatkozásokban szerepelnek. A CASE-002-t a review-zott commitnál, a CASE-003-at a merge-elt dokumentációs commitnál hivatkozzuk. A későbbi öt szál külön, forrásindexelt rekordot kapott.

### 3.3 Értelmezés

A findingokat és mutációszámokat csak a megadott tesztkészlet és hatókör szerint jelentjük. Nem vonjuk össze őket ügynökteljesítmény-mutatóvá. Az esetek feladata, review-hatókörük, kontrolljaik, evidenciaelérhetőségük és időzítésük eltért.

## 4. Implementáció és forrásalap

Az esetek a meglévő CIR-repositoryk rutinszerű munkájából származnak. Rekordjaik verziózott feladatleírásokat, repository-ágakat és pull requesteket, automatizált integritási vagy regressziós ellenőrzéseket, review-findingokat, korrekciós commitokat és tulajdonosi döntéseket írnak le. A CASE-003 élő GitHub-megfigyeléseket és repository-governance ruleseteket is használt.

Az implementációra vonatkozó állításokat a hivatkozott esetrekordok és CI-források korlátozzák. A sikeres CI azt igazolja, hogy egy adott revízión mely ellenőrzések futottak le; nem bizonyítja, hogy a tesztkészlet teljes vagy a kutatási állítás igaz. Hasonlóképpen egy digest értékhez viszonyított bájtazonosságot igazolhat, de önmagában nem azonosítja, ki állította elő vagy fogadta el a tartalmat.

## 5. Eredmények és evidencia

### 5.1 CASE-001 — Core-integritáskapu

Egy valós integritáskapu-feladatot retrospektív megfigyelésre választottak. A rekord szerint a Codex review-ja és célzott mutációs kontrolljai hat tesztelési hiányt tártak fel. A későbbi tesztek mind a 18 célzott mutációt megölték, miközben a validátor és a sémák változatlanok maradtak. A mutációkészlet célzott volt, nem tartalmazott elkülönített, visszatartott részt. Idő-, token- és összehasonlítható költségadat nincs. Az eset nem független reprodukció.

### 5.2 CASE-002 — Függőség rögzítése

Egy függőségrögzítési feladatot öt témarepositoryban valósítottak meg. A review két hiányzó negatív kontrollt azonosított a függőség-ellenőrzőben: az izolált upstream munkafakönyvtár-összehasonlítást és a Git replacement objektum kontrollját. A korrekciós tesztek mindkettőt kezelték. A ciklus specifikációpontosítást és külön tulajdonosi elfogadást is rögzített. Az öt telepítés közös implementációt és teszteket használt, ezért nem függetlenek.

### 5.3 CASE-003 — Repository-governance

A governance-modellt implementálták, review-zták, élő GitHub API-megfigyelések alapján korrigálták, majd külön tulajdonosi felhatalmazás mellett vezették be. Az eseményrekord architekturális, normalizációs, evidencia-, transport-, végrehajtási ütemezési és dokumentációs attribúciós korrekciókat tartalmaz.

A rollout hét aktív repository-rulesetig jutott. A szervezeti szintű leltár ott UNKNOWN maradt, ahol nem volt hozzáférés, miközben az egyes repositoryk szabályai visszaolvashatók voltak. A szerveroldali elutasító viselkedést nem demonstrálták közvetlenül. Az időbélyegek azt is kimutatták, hogy a későbbi aktiválások a korábbi CI-futások befejezése előtt történtek. Ezt eljárási eltérésként dokumentálták; oka ismeretlen maradt.

### 5.4 CASE-004 — Prediktív lezárás fejlesztése és a nyom teljességének korlátozott vizsgálata

**Megfigyelt események.** A `merkle-ci#4` issue 2026-12-13-án nyílt meg „CIR-05-CASE-004 — Implement predictive DC-001 closure with synthetic controls” címmel. A leírás a munkát implementációra és szintetikus konformanciára korlátozta, és review-ig megtiltotta a jelölt vizsgálatát. A fejlesztés a #20 PR-ral folytatódott (merge: `e6c0fb38b5bedb6d9a0eed9543058077a8360090`), majd a #21 PR-ral (merge: `0ed372362895bf7797d1210399c58bc114ff782a`), végül a #22 PR-ral (merge: `0ddf1cafafd0e899b24b22c18cfdeb5b380ffd35`). A munkában szintetikus predikciós/validációs kontrollok, csomag-inicializálási függőségzárás, futásidejű evidencia-kötés és költségrekordok, valamint célzott integritási javítások szerepeltek. A későbbi, körülhatárolt P2.5 próba azt vizsgálta, hogy a meglévő megfigyelő képes-e igazolni a protokoll futásidejű teljességi kapuját.

**Ellenőrzött evidencia.** Az issue és a merge-elt commitok repository-rekordok. A rögzített `0ddf1cafafd0e899b24b22c18cfdeb5b380ffd35` forrásban a `runtime_trace.py` minden jelentésben `trace_completeness=UNVERIFIABLE` és `prediction_eligible=false` értéket állít; a forrásszintű kontroll órát, mmapot és előre megnyitott fájlleírót érintő vakfoltokat vizsgál. A P2.5 archívum megőrzi a közvetlen és a hálózatmegosztás nélküli bubblewrap-parancsot, a környezeti rekordot, a kimenetet, a szűrt syscall-nyomokat és az SHA-256 manifestet. Mindkét órakontrollban a Python falióra- és monotonikusóra-leolvasása értéket adott vissza, miközben a kiválasztott `strace` kimenet üres maradt. Ez az adott kontrollokban megfigyelői rést igazol; az óra implementációs útját nem azonosítja. A korábbi szűretlen nyom három `getrandom` sort tartalmaz, de az eredeti parancs és időpont UNKNOWN. Jelöltkódot, tesztet, eredményt, jelölt-CI-t vagy commitpárt nem vizsgáltunk és nem futtattunk.

**Módszertani következtetés.** Mivel releváns óraadat használható úgy, hogy nem jelenik meg a kiválasztott syscall-nyomban, egy nyomhiány nem igazolja, hogy az óraolvasás nem történt meg. Ezért a P2.5 első elfogadási feltétele nem teljesült, és a megvalósíthatósági próba NO-GO-val leállt. Ez a tesztelt, körülhatárolt környezetben a jelenlegi megfigyelő készenlétére vonatkozó negatív eredmény, nem bizonyíték a DC-001 újrafelhasználási hipotézise mellett vagy ellen. A P2.5 rekordban leírt, kikényszerített függőségi szerződés csak koncepció; nem implementáltuk és nem értékeltük.

Az issue elfogadottnak nevezi az EXP-001 v1.2.0-t, miközben a hivatkozott pontos protokollfájl tulajdonosi elfogadást függőben lévőként jelöl. A beszélgetésből származtatott review nem hitelesített GitHub-review. Ezért a protokollelfogadást ebben az esetben nem tekintjük ellenőrzöttnek; a tulajdonosi döntési rekord továbbra is nyitott. Az issue megelőzte a munkát, így az implementációs hatókört előzetesen rögzítette, de ehhez az esethez kvalitatív kódolási tervet nem regisztráltak.

### 5.5 Esetek közötti mintázatok

A CASE-001–004 esetekben a korrekciók tárgya volt implementáció, teszttervezés, specifikáció, reprezentáció, evidenciaintegritás, megfigyelési környezet, végrehajtási eljárás és jelentéskészítés. Ez leíró taxonómia, amely az esetdokumentáció során alakult ki.

Az esetek megmutatják, miért számít az evidencia típusa. A CASE-002-ben izolált negatív kontroll kellett, mert egy összetett tesztben a módosított lokális fájl elfedhette a hiányzó upstream munkafakönyvtár-ellenőrzést. A CASE-003-ban a sandbox transporthibáját elkülönítették a távoli repository állapotától, ezért a collectort nem módosították pusztán azért, mert egy megfigyelési csatorna hibázott. Később a rollout időbélyegei a sikeres befejezés ellenére eljárási eltérést mutattak. Újabb review az eredeti CI-naplókkal korrigálta a korábbi tesztösszesítést.

E példák szerint a műszaki eseményekről alkotott állításokat is korrigálni kellhet. Nem bizonyítják, hogy a munkafolyamat kevesebb hibát okozott, vagy hogy az ügynökök közötti review jobb az önreview-nál vagy az emberi review-nál.

### 5.6 Későbbi, öt szálat érintő munkacsomag: külön, nem preregisztrált megfigyelés

A CASE-001–003 után egy beszélgetésben irányított munkacsomag párhuzamosan vitte előre az öt meglévő kutatási szálat. Ez elkülönül a CASE-004-től, külön nem kapott előzetes regisztrációt, és nem kezeljük kontrollált összehasonlításként. Forrásindexelt eseményrekordja megőrzi a sikeres karakterizációkat, blokkolt munkát, sikertelen próbálkozásokat és attribúciós korlátokat ([CIR-RESEARCH-OBS-001](https://github.com/CentralInfraResearch/agentic-engineering/blob/b01d661e5ca2517b8e30b838df33b32a38d407b1/experiments/evidence/CIR-RESEARCH-OBS-001.md)).

A CIR-02-ben egy második forrásaudit öt új, forrással alátámasztott különbségjelöltet adott, és a hét korábbival együtt adjudikálta a listát. Az auditot egyetlen kódoló végezte, nem vakon; a jelöltlista nem befagyasztott nevező, CIC-leképezés vagy mérés nem történt.

A CIR-03 forrásreview-ja szerint a Forms materializálja az eredet-metaadatot, míg a rögzített L2-híd csak értékeket továbbít, az Engine-adapter pedig Authored eredetűként rekonstruálja a bemeneteket. Az értékalapú és eredetérzékeny összehasonlítást az upstream útvonal és a forrásban definiált eredetérzékeny oracle hiánya blokkolta. Helyettesítő szemantikát nem vezettek be.

A CIR-04-ben rögzített forráson futtatható kontrollok három szerializációs/gyökéregyezési hipotézist karakterizáltak. A tesztelt függvényszintű egyezéseket támasztják alá, nem az elfogadott objektumok elérhetőségét, fogyasztói jelentést vagy biztonsági következményt.

A CIR-01-ben egy korlátozott, szintetikus pozitív/negatív kontroll ment át CI-ben. A bájtszinten ellenőrzött statikus lezárás és a teszt által megadott, zárt világot feltételező nyugta változatlan gyermekre REUSE, importált forrásváltozás után RERUN döntést adott, majd a gyermekteszt az elvártnak megfelelően megbukott. A teszt ellenőrzi az importált modul forrásútvonalát és kikapcsolja a Python bytecode-cache-t. Egy kontrollált utánvizsgálat megmutatta, hogy a gyors, azonos méretű forráscsere cache mellett korábban átengedte a gyermektesztet. A korábbi próbálkozásokat megőrizték a CI-előzmények: első bukás ([49169516022 futás](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49169516022)), szintaktikai hiba ([49169971112](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49169971112)), váratlanul sikeres gyermekteszt függőségváltozás után ([49170176096](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49170176096)), továbbá korábbi szintaxis- és collector-vizsgálatok ([49168954054](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49168954054), [49169187024](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49169187024), [49169385473](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49169385473)). A végső korlátozott eredmény nem bizonyítja a futásidejű függőségi evidencia teljességét vagy hitelességét. A valódi OS-tracer lefedettsége hiányos, ezért előrejelzésre nem jogosult; a Click-mérés továbbra is HOLD.

A CIR-05 eseményrekordja elkülöníti a platformrekordokat a résztvevői állításoktól, és a korábbi HTTP 403 hozzáférési eseményt a későbbi artifactletöltési HTTP 401-től. A tulajdonos azt közölte, hogy a korábbi, széles jogosultságú tokent nem vonja vissza; ez nem szolgáltatói oldali evidencia. A token provider állapota, a rotáció és a tényleges kitettség UNKNOWN. Az öt munkaszál feladatai és evidenciái eltértek, ezért eseményszámaik nem hasonlíthatók össze ügynökteljesítményként.

## 5.7 Történeti evidencia integrálása

A rögzített Factory-pillanatban a `jobs/index.yaml` 84 indexelt feladatbejegyzést tartalmazott: 44 parent nélküli és 40 child/follow-up rekordot. Státuszuk 46 `done`, négy `error` és 34 `pending` volt. Az index 2026. december 3-án készült, ezért nem teljes számbavétele minden valaha létrehozott vagy törölt feladatnak. Tizenegy rekordban költség- és turn-adat is volt, egyben csak turn-adat, 72 rekordban egyik sem. Befejezési idő 50 rekordnál, kezdési és befejezési idő együtt 49 rekordnál szerepelt. Az újrapróbálások, folytató feladatok és beágyazott kísérletek összefüggő megfigyelések, nem független feladatok. A hibás és folytatott esetek, köztük a wrapper-finalizálási hibák és használati korlát miatti megszakítások is a történet részei. Ez a forrás az indexelt munkafolyamat és adathiány korlátozott, adott időpontra vonatkozó leírását támasztja alá, önmagában longitudinális beszámolót, oksági hatékonyságot vagy ügynökfüggetlenséget nem.

A tételenkénti eredet, hatókör, kapcsolat, forrásrevízió, deduplikációs család és korlát a [történeti evidencia-dossziéban](https://github.com/CentralInfraResearch/agentic-engineering/blob/ce1ba14941c21c6b8bffce3288c5339f16009d5c/artifacts/CIR-05-E001-dossier.json) található. A dosszié evidenciaindex, nem helyettesíti a rögzített upstream forrásokat. Az ebben a körben nem ellenőrzött nyers upstream SHA-256 értékek UNKNOWN státuszban maradnak.

Ugyanennek a rögzített Factory-indexnek hét, kiválasztott `review.md` fájlját is feldolgoztuk. Heterogén eseményeket dokumentálnak: sikertelen futást és folytatást, amelyet a reviewer állításainak javítása követett; egy negatív kontroll visszavonását, amely két teszt hibáját eredményezte; valós OCI-útvonalon feltárt hibát; olyan review-t, amelyben nem volt további ügynök vagy független emberi reviewer; kihagyott specifikációs kaput; valamint olyan auditot, amely kilenc állított résből csak kettőt ellenőrzött függetlenül. A kiválasztás célzott, ezért ez a hét rekord nem becsüli meg az események gyakoriságát. Az indexben rögzített költségmezők decimális összege 134.3395561999999992 USD, a közölt, kerekített összeg 134.3396 USD; ez kerekítés, nem további költség. Egy külön Forms-oracle rekord költség/turn adatai feloldatlanul eltérnek, egy POC-A2 review pedig 149 tesztet említ a helyi 150 PASS eredménnyel szemben; ezeket az értékeket külön tartjuk.

## 6. Diszkusszió

A legerősebb alátámasztott következtetés leíró: négy körülhatárolt mérnöki folyamatmegfigyelésben a verziózott feladat- és elfogadási artifactok, repository-változások, CI-futások, review-k, korrekciók és külön tulajdonosi döntések ellenőrizhető eseménysort alkottak. A CASE-004 ezen belül szintetikus megvalósíthatósági leállást mutatott: a kiválasztott nyom nem rögzített egy sikeres óraolvasást, ezért a teljességi kapu nyitva maradt. A rekord megőrzi a bizonytalanságot és sikertelen eseményeket, köztük eljárási eltéréseket és összefoglalók későbbi javítását.

Ez nem bizonyítja, hogy a külső rögzítés vagy a keresztreview okozta a megfigyelt korrekciókat. A résztvevők közös háttérismerettel rendelkeztek, a feladatok nem voltak párosítva, és a review-erőfeszítés, valamint az evidencia elérhetősége eltért. Egy későbbi reviewer a vizsgálati hatókör vagy célzott kontroll miatt találhatott hibát, nem feltétlenül az ügynökök általános képességkülönbsége miatt. A CASE-004 a kiválasztott tracer korlátját mutatja a rögzített, körülhatárolt próbákban; nem bizonyítja, hogy egy alternatív megfigyelő megoldaná a teljességet. Az öt szál kutatásspecifikus mérnöki és forráselemzési példákat ad, de nem bővíti a CASE-001–004 esetekből álló tervet, és nem ad összehasonlító feltételt.

A repository- és CI-evidencia javítja a kiválasztott műszaki események visszakövethetőségét, de nem dönti el az attribúciót, oksági hozzájárulást vagy a megfigyelések teljességét. Egy transporthiba miatti UNKNOWN nem értelmezhető a távoli rendszer negatív megfigyeléseként; a sikeres tesztkészlet nem bizonyítja a kutatás teljességét; a digest pedig nem bizonyít szerzőséget vagy emberi elfogadást.

## 7. Korlátok

A megfigyelési időszakban nem készült teljes nyilvántartás az összes felmerült, elindított, félbehagyott vagy ki nem választott feladatról; ezért az alkalmas feladatok nevezője és a kiválasztási torzítás mértéke ismeretlen. A tulajdonos szakértelme, feladatválasztása, koordinációja és elfogadási döntése a folyamat része volt, de ezek ráfordítását és önálló hatását nem mértük. A résztvevők ismerték a CIC hátterét és egymás munkájára építettek, így a megfigyelések nem támasztanak alá ügynökfüggetlenséget; közös fogalmi háttér közös torzítást is okozhat. Az esetek leíró esettanulmányok, kontrollcsoport, összehasonlítható ráfordítási adatok és előre rögzített feladatbeválasztási nevező nélkül nem alkalmasak hatékonysági vagy oksági állításra.

Ez kis léptékű, négy nem független esetet tartalmazó megfigyeléses tanulmány. Nincs párosított A/B/C összehasonlítás, vak kiosztás, visszatartott feladathalmaz, független reprodukció vagy összehasonlítható idő-, token- és költségadat. A CASE-001 retrospektív; a CASE-002 és CASE-003 prospektíven regisztrált, de a későbbi kutatási munkát nem szabad visszamenőleg preregisztráltnak minősíteni. A CASE-004 P2.5 NO-GO eredménye kizárólag a megfigyelő készenlétére vonatkozik, és nem bizonyíték az újrafelhasználás biztonsága mellett vagy ellen. A mérés tudata módosíthatta a későbbi B ciklusokat. A résztvevők ismerték a CIC fogalmi hátterét, és egymás munkájára építettek; a megfigyelések nem bizonyítják a független újrafelfedezést.

A mutációs eredmények célzott, nem visszatartott készletekre vonatkoznak. Az öt repositoryban végzett CASE-002 rollout közös implementációt és teszteket használt. A CASE-003 szerveroldali elutasító viselkedését nem demonstrálták közvetlenül, a CI-ütemezési eltérés oka ismeretlen. Egyes szerepattribúciók és interakciós részletek résztvevői rekordokra támaszkodnak. A későbbi öt szál beszélgetésben irányított és nem preregisztrált; a CIR-02 nevezője nincs befagyasztva, a CIR-03 eredetérzékeny útvonala blokkolt, a CIR-04 kontrolljai karakterizációk és nem biztonsági hatásvizsgálatok, a CIR-01 pozitív REUSE eredménye szintetikus, zárt világot feltételező nyugtára épül. A valódi tracer lefedettsége továbbra is hiányos. A token provider állapota UNKNOWN.

A szakirodalmi rész szelektív, nem szisztematikus áttekintés. A tanulmány nem szolgáltat megerősítő evidenciát a CIR-05-C001 állításhoz.

## 8. Következtetés

Négy körülhatárolt megfigyelésből három természetes módon kialakult mérnöki eset (CASE-001–003), a negyedik pedig külön kezelt, szintetikus implementációs megvalósíthatósági megfigyelés (CASE-004). Együttesen repositoryhoz kapcsolt megfigyeléseket adnak a külső feladat- és kritériumrögzítésről, review-ról, korrekcióról, validációról és külön tulajdonosi döntésekről. Azt mutatják, hogy az eseménysor ellenőrizhetővé tehető a sikertelen próbálkozások, ismeretlenek és attribúciós korlátok megőrzése mellett. Oksági előnyt, összehasonlító ügynökteljesítményt vagy általánosíthatóságot nem igazolnak.

A CIR-05-C001 státusza proposed. Megerősítő eredmény nincs. Egy jövőbeli vizsgálatnak előre definiált jogosultfeladat-beválasztásra, a sikertelen és kizárt esetek megőrzésére, összehasonlítható erőfeszítés- és költségadatokra, valamint az eredmények megismerése előtt rögzített kimenetekre lenne szüksége. A/B/C összevetéshez párosított feladatok, modellek, információhozzáférés, keretek és kiosztási szabályok is kellenének.

## AI-közreműködés és szerzőség

A `CITATION.cff` alapján javasolt egyedüli szerző Sinkó Gábor Zoltán; tulajdonosi megerősítése még függőben van. Az OpenAI Codex (GPT-6) a CASE-004 megfigyelési rekordját a rögzített issue, PR-ok, forrásrevíziók és megőrzött P2.5-evidencia alapján fogalmazta meg, továbbá előkészítette a v0.17 kéziratkorrekcióit és az eredeti kiadói/preprintforrásokra épülő bibliográfiai ellenőrzéseket. A ChatGPT adta a feladatkeretet és a beszélgetésben rögzített review-irányokat. AI-rendszer nem szerző. Független tudományos review vagy a jelölt végső tulajdonosi jóváhagyása nincs állítva; a tényeket és értelmezéseket emberi szerzői ellenőrzésnek kell alávetni.

## Reprodukálhatóság

A repositoryban az összesített cenzus és az újraépítő script is szerepel, a forrás-YAML másolata nem. A cenzushoz kötődő két JSON-állományt a jogtisztázásig ki kell hagyni a külső terjesztési csomagból. Egy korábbi, helyi futtatást 2026-12-14-én 18:43 UTC-kor rögzítettünk: a scriptet a CIR-05 #11 PR-ág `e798a61f95a1bc911286776db493c4e712ba91fa` HEAD-jéről töltöttük le, majd a rögzített forrásbájtokon futtattuk a `python3 rebuild_census.py` parancsot. A helyi script SHA-256-a `a086d19385597cd253b6b4cca0581cbb63cd1ff1fc210116981dd07aca10e94f` volt; a forrás commitja, Git-blobja és nyers SHA-256-a alább szerepel. A futás sikeres Git-blob-ellenőrzést és olyan 84 rekordos kimenetet jelentett, amely JSON-ként beolvasva megegyezett a csomagban szereplő cenzussal; a nyers JSON-bájtok a kulcsok sorrendje miatt eltérnek. A generált kimenetet és a gépi futtatási rekordot a `paper/supplementary/CIR-05-reproducibility/` könyvtár őrzi. Ez korábbi helyi futtatás, nem CI-futás és nem független reprodukció; a Python/PyYAML-verzió és a további környezeti részletek UNKNOWN állapotúak. A v0.17 jelölt elkészítésekor a scriptet nem futtattuk újra; a futtatási rekord `current_manuscript_revision: v0.15` mezője a korábbi rekordkészítés akkori kéziratverzióját jelöli, nem ezt a jelöltet. Factory-feladatot nem hajt végre, és történeti munkát sem játszik vissza.

A feladatpopuláció leírása a `CentralInfraCore/cic-factory@4c0f4763c92ec74353e8eaa75cf6883f7b2b6946:jobs/index.yaml` forrásfájlhoz kötött (generálva: 2026-12-03 21:55:13 UTC; Git-blob: `f0dc73753355a6ddf64af0be862d43cc0c4ace10`; nyers SHA-256: `9765eb5e6a2747acaff13f08b13329f05d4f60bef1b9b968a1cd3890a940bd19`), valamint a kapcsolódó `6edef71` factory-core specifikációhoz. Az index 84 feladatbejegyzést tartalmaz: 44 parent nélküli és 40 child/follow-up rekordot. A snapshot időpontjában rögzített státuszok: 46 done, 4 error és 34 pending. A parent-hivatkozások az indexelt populáción belül feloldhatók.

A költség- és időtartammezők hiányosak: 11 rekordban költség- és turn-adat is van, egy további rekordban csak turn-adat, 72 rekordban egyik sincs. Befejezési időbélyeg 50 rekordnál, kezdési és befejezési idő együtt 49-nél található. Ezek az időbélyegek nem aktív ráfordítási mértékek. A pending rekordok a snapshotnál jobbról cenzoráltak; az error heterogén állapot, a done pedig a Factory output/review kapuját jelenti, nem független minőségbiztosítást. A négy esettanulmány mintavételi kerete különböző; a CASE-002 öt repositoryja közös implementációt használ, ezért nem öt független eset. A későbbi ötszálas megfigyelések retrospektívek, nem preregisztráltak. A token provider állapota és a rotáció UNKNOWN.

A kiegészítő könyvtár a 84 rekord összesített cenzusát, az újraépítő scriptet és a pontosan rögzített upstream commitból történő forrásletöltés útmutatóját tartalmazza; a nyers YAML-t nem másolja le. A script a számlálás előtt ellenőrzi a Git-blobazonosítót. A dosszié hét kiválasztott `review.md` fájlt mutat be kvalitatív példaként, nem véletlen mintaként. Két eltérés nyitott: a Forms-oracle költség/turn elszámolása, valamint a POC-A2 149 kontra 150 tesztszáma. A csomag nem állítja helyre a kihagyott, elutasított, törölt vagy indexbe fel nem vett munkákat.

## Kiegészítő artifactok

A v0.17 repositorycsomag tartalmazza a `paper/supplementary/CIR-05-LITERATURE-REVIEW-002.json` fájlt, a `paper/supplementary/CIR-05-publication-candidate-v0.17/finding-matrix.md` és `rights-inventory.md` review-rekordokat, valamint a `paper/supplementary/CIR-05-reproducibility/` öt állományát: `README.md`, `index-census.json`, `rebuild-execution-2026-12-14.json`, `rebuild-output-2026-12-14.json` és `rebuild_census.py`. A négy esetrekord rögzített revízióra mutató hivatkozással szerepel alább. A rögzített upstream `jobs/index.yaml` nem kerül újraterjesztésre, mert forrásrepositoryja AGPL-3.0 licencet jelez; pontos commit, Git-blob és nyers SHA-256 azonosítja, a rebuild script pedig számlálás előtt ellenőrzi a Git-blobot. A történeti futás Python- és PyYAML-verziója UNKNOWN. A csomag nem tartalmaz teljes feladatbeviteli nyilvántartást, minden nyers Factory-rekordot vagy független reprodukciós evidenciát. A hiányzó értékek és hozzáférési korlátok megmaradnak; költségimputáció nem történt.

## Hivatkozások

- CASE-001 forrásrekord a vizsgált revízión: [CIR-05-CASE-001.md](https://github.com/CentralInfraResearch/agentic-engineering/blob/bf90ea0304960939ebcaa1d5f7496988ec1520ba/experiments/observations/CIR-05-CASE-001.md).
- [CASE-002 prospektív megfigyelés a review-zott commitnál](https://github.com/CentralInfraResearch/agentic-engineering/blob/2f5bb057688ddf72a8d705820980c03d086c0119/experiments/observations/CIR-05-CASE-002.md).
- [CASE-003 merge-elt dokumentáció](https://github.com/CentralInfraResearch/agentic-engineering/blob/bf90ea0304960939ebcaa1d5f7496988ec1520ba/experiments/observations/CIR-05-CASE-003.md).
- [CASE-004 megfigyelési rekord](https://github.com/CentralInfraResearch/agentic-engineering/blob/ce1ba14941c21c6b8bffce3288c5339f16009d5c/experiments/observations/CIR-05-CASE-004.md), [implementációs merge](https://github.com/CentralInfraResearch/merkle-ci/commit/0ddf1cafafd0e899b24b22c18cfdeb5b380ffd35), valamint [P2.5 evidencia-csomag](https://github.com/CentralInfraResearch/merkle-ci/tree/f5c61e3d8e3379854e5d615ec83ed35ed48e6577/experiments/evidence/CIR-01-P2.5-FEASIBILITY-001).
- [CIR-RESEARCH-OBS-001 forrásindexelt eseményrekord](https://github.com/CentralInfraResearch/agentic-engineering/blob/b01d661e5ca2517b8e30b838df33b32a38d407b1/experiments/evidence/CIR-RESEARCH-OBS-001.md).
- [CIR-REVIEW-001 beszélgetésből származó kritika és elbírálás](https://github.com/CentralInfraResearch/agentic-engineering/blob/ce1ba14941c21c6b8bffce3288c5339f16009d5c/experiments/evidence/CIR-REVIEW-001.md).
- [METR 2026. februári módszertani frissítés](https://metr.org/blog/2026-02-24-uplift-update/).
- Tang, X., Kim, K., Song, Y., Lothritz, C., Li, B., Ezzini, S., Tian, H., Klein, J., & Bissyandé, T. F. (2024). CodeAgent: Autonomous Communicative Agents for Code Review. *Proceedings of EMNLP 2024*, 11279–11313. [Kiadói rekord és DOI](https://aclanthology.org/2024.emnlp-main.632/).

### További feldolgozott szakirodalom

- Walsh, J. P., & Ungson, G. R. (1991). Organizational Memory. *Academy of Management Review*, 16(1), 57–91. https://doi.org/10.5465/AMR.1991.4278992.
- Nevo, D., & Wand, Y. (2005). Organizational memory information systems: a transactive memory approach. *Decision Support Systems*, 39(4), 549–562. https://doi.org/10.1016/j.dss.2004.03.002.
- Hamza, M., Siemon, D., & Awan, W. N. (2026). Does Working with AI Agents Change How Developers Code, Test, and Review? *ESEM 2026*, LIPIcs 394, Article 67, 67:1–67:13. [Kiadói teljes szöveg és DOI](https://doi.org/10.4230/LIPIcs.ESEM.2026.67).
- Becker, J., Rush, N., Barnes, E., & Rein, D. (2025). Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity. arXiv:2507.09089v2. https://arxiv.org/abs/2507.09089v2.
- Gloaguen, T., Mündler-Sasahara, N., Müller, M. N., Raychev, V., & Vechev, M. (2026). Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents? arXiv:2602.11988v3. https://arxiv.org/abs/2602.11988v3.
- Díaz, J., Pérez, J., & Gil-Borrás, S. (2026). Methodological Harness in Agentic Software Engineering: An Empirical Study on Mining Software Repositories. arXiv:2609.32014v1. https://arxiv.org/abs/2609.32014v1.
- Zhang, B., Li, J., Luo, C., Tang, Y., Zhang, W., Piao, S., Liu, D., Ma, S., & Ma, X. (2026). MemoSync: Co-Managing Developer-Agent Metamemory Across Contexts. arXiv:2611.24165v1. https://arxiv.org/abs/2611.24165v1.

