# ELYNDRA V7.0 — التحول البصري، الخطوة 1: الشخصيات

## V7.4 — real running, eight outfits for Mahdi

- Run button now plays the captured fast run (Rocketbox run_fast_01) at 5.2 m/s instead of a sped-up jog.
- Eight new male characters with different clothes (Male_Adult 06, 08, 09, 16, 17, 20, 21 and Business_Male_01; MIT), with the 9 outfit colours. Each outfit is a different person (face changes too).
- Desktop headless Chrome screenshots and Node simulations (56 + 64 pass). Not tested on an iPhone.

## V7.3 — natural walk and run

- Normal walking was playing the sped-up run clip. Walk now plays the walk clip (1.9 m/s), the run button plays the run clip (4.6 m/s); both were 4.2 / 8.5 m/s before.
- Removed a doubled forward lean and straightened the walking back.
- Checked with frame captures in desktop headless Chrome and the Node simulations (56 + 64 pass). Not tested on an iPhone.

## V7.2 — new car for Souji, new women, outfit colours

- Souji's car is now a different, detailed model: "Car Concept" from Khronos glTF-Sample-Assets (CC BY 4.0, see assets/car/LICENSE.txt), painted pink, open roof, with reflections and filmic tone mapping. Mahdi's car is still the older hand-built one.
- Six new young women with different outfits (Microsoft Rocketbox Female_Adult 01, 03, 05, 08, 11, 15; MIT), 9 outfit colours each (only the garment is repainted). Menu > Character / Outfit colour. The partner sees the choice.
- Tested in desktop headless Chrome (screenshots, two pages with a simulated relay) and the two Node simulations (56 + 64 pass). Not tested on an iPhone; frame rate not measured. The car is about 200k triangles.

## V7.1 — no more overlapping players

- Entering/leaving a building, fast travel and leaving a ride now place the two players side by side.
- A soft personal-space rule stops one player walking through the other (not applied during hugs, holding hands, rides or vehicles; a seated player is never pushed).
- Roller coaster: both riders sit next to each other in the same front carriage.
- Tested in desktop headless Chrome with two pages and a simulated message relay (not real MQTT, not an iPhone). All six rides measured: partners 0.74–3.4 m apart (carousel = neighbouring horses).

## التغييرات
- شخصيتين بشريتين بهيكل عظمي وخامات (بدل الدمى): رجل (عادي / ثوب)، امرأة (عادي / حجاب / عباءة). من الإعدادات.
- مشي وركض ووقوف بحركة ملتقطة من ممثلين؛ العناق ومسك الإيد والقعدة والنوم والسياقة تشتغل على نفس الأجسام.

## الأصول
- Microsoft Rocketbox، رخصة MIT (assets/LICENSE-Rocketbox.txt).
- 6,500–9,000 مثلث وحوالي 1 ميگا لكل شخصية؛ ملف حركات 1.3 ميگا؛ تنحمل بس المستخدمة.

## التصنيف
| الشي | الحالة |
|---|---|
| الشخصيات، المشي، الركض، الأزياء الخمسة | منفذ |
| العناق، مسك الإيد، القعدة، النوم على الأجسام الجديدة | جزئي: الأصابع ما تتشابك وممكن تداخل بسيط |
| تعابير الوجه ورمش العين | غير منفذ (الفقاعات مثل قبل) |
| تسريحات وقبعات ونظارات على الشخصيات الجديدة | غير منفذ |
| المباني، الأشجار، الأرض، الماي، السيارات، الإضاءة والظلال | غير منفذة (الخطوة الجاية) |

## الاختبارات والحدود
- محاكاة 56 + 64 ناجحة. صفحتين بـ Chrome: تحميل الشخصيات، المشي، العناق، القعدة، النوم، السيارة.
- ما انجرب على آيفون، وما انقاس FPS.

## الجاية
منطقة نموذجية في حي سوجي الرومانسي: أرض وماي وأشجار وإضاءة، بعدها المباني والسيارة.

---

# ELYNDRA V6.4

- **سيارة سوجي (وردية):** بس شخصية المرأة تسوقها، والشريك يركب وياها. السيارة الحمرة مثل قبل. "استدعاء سيارتي" يجيب سيارة كل واحد.
- **النوم سوة:** زر "ننام سوة ♥" جنب سرير البيت من يكون الاثنين قريبين، ولحاف جديد يغطيكم.
- لازم التحديث على التلفونين (بروتوكول 8).

الاختبارات: محاكاة 56 + 64 ناجحة، وصفحتين بـ Chrome (السيارة والنوم). ما انجرب على آيفون.

---

# ELYNDRA V6.3 — المرحلة 0 (تدقيق وتثبيت)

## التغييرات (CHANGELOG)
- **إصلاح:** داخل كل المباني كانت الكاميرا محشورة بالباب وتباوع للأرض. هسة تنشاف الغرفة، والحيطان القريبة تختفي.
- **جديد:** كاميرا 📷 (صورة، سيلفي، ألبوم، حفظ/مشاركة، حذف). الصور تنحفظ بمتصفح التلفون نفسه.
- **جديد:** شخصية امرأة (فستان، شعر طويل). أول دخول للمدعو تكون امرأة، وتتغير من الإعدادات.
- **إصلاح:** زر "خلص" كان راكب على "اركض".

## حالة الأنظمة (بعد التدقيق)
| النظام | الحالة |
|---|---|
| المشي، دخول الغرف، اتصال لاعبين، العناق | شغال، انفحص بمتصفح حقيقي (Chrome، مو آيفون) |
| الكاميرا والألبوم | شغال بـ Chrome؛ الحفظ/المشاركة على Safari ما انجرب |
| باقي التفاعلات، ألعاب مدينة الألعاب، ألعاب الجوائز، القيادة | ناجحة بالمحاكاة؛ ما انشافت كلها بصرياً |
| المباني الداخلية | تنفتح، بس القوالب متشابهة والأثاث بسيط (جزئي) |
| المحلات والمقاهي | قوائم وشراء للحقيبة؛ بلا تحضير أو موظفين (جزئي) |
| البيت | غرفة واحدة؛ القصر غير منفذ |
| السيارات | سيارة وحدة؛ المعرض والدراجات والطائرات غير منفذة |
| العائلة، الهاتف الكامل، المغامرات، الناس داخل المحلات | غير منفذة |
| رسوم عالية / GLB | غير منفذة |

## الاختبارات
- محاكاة: 56 + 64 فحص ناجحة، وفحص النصوص العربية ناجح.
- Chrome بحجم آيفون مع صفحتين ووسيط محلي بديل: الاتصال، العناق، السيلفي، الألبوم. لا يثبت الأداء ولا وسيط الإنترنت ولا Safari.

## تجربة على آيفونين
1. حدّثوا الصفحة بالتلفونين.
2. ادخلوا نفس العالم، وادخلوا أي محل.
3. 📷 ثم سيلفي ثم التقط ثم "حفظ / مشاركة".
4. ♥ سوة ثم عناق.

## المرحلة الجاية (A)
شكل الشخصيات والوجوه، ثم القصر (أول طابق بمطبخ يشتغل).

---

# ELYNDRA

A small mobile 3D world for two players. Single file: `index.html`.

## V6.2 — Souji romantic district, real rides, booth games (2026-12-25)

Refresh both iPhones (protocol changed). Previous version: `v6.1/index.html`.

| Feature | Status |
| --- | --- |
| Money balance removed, nothing is ever charged; bag, clothes and tickets saved per phone | IMPLEMENTED BUT NOT TESTED ON TWO PHYSICAL DEVICES |
| حي سوجي الرومانسي: castle, lake, bridge, fountain, gardens, pastel street, 7 enterable places | IMPLEMENTED BUT NOT TESTED (interiors reuse the room templates) |
| Fireworks surprise seen by both | IMPLEMENTED BUT NOT TESTED ON TWO PHYSICAL DEVICES |
| Games City: carousel, Ferris wheel, swinging ship, drop tower, roller coaster; lake boat | IMPLEMENTED BUT NOT TESTED ON TWO PHYSICAL DEVICES |
| Whack-a-mole, ring toss, tickets, 4 prizes | IMPLEMENTED BUT NOT TESTED ON TWO PHYSICAL DEVICES |
| Other booths, water park, bumper cars, go-karts, haunted house | NOT IMPLEMENTED |
| Car dealership and several cars, bicycles, motorcycles | NOT IMPLEMENTED |
| Aircraft and flights, homes, furniture ownership | NOT IMPLEMENTED |
| GLB models / PBR overhaul | NOT IMPLEMENTED (shapes built in code) |

### How to test on two iPhones
1. Refresh both pages, join the same world.
2. Menu → Go to Games City. Stand on a pink circle, both press Ride, then Get off.
3. Blue booth: play whack-a-mole. Purple booth: redeem a prize.
4. Menu → Go to Souji romantic district. Walk in the castle door, try the lake boat, press the fireworks circle.
5. Buy something on each phone, reopen, check each bag.

Checks were run in a Node simulation with a stand-in 3D library. Nothing was rendered.

## V6.1 — Souji City, Games City, unlimited money (2026-12-25)

Names: the main city is **مدينة سوجي** (Souji City). The amusement destination inside it is **مدينة الألعاب** (Games City).

| Feature | Status |
| --- | --- |
| New names on map, navigation, building names, road gates | IMPLEMENTED BUT NOT TESTED ON TWO DEVICES |
| Unlimited money, each phone keeps its own bag and clothes | IMPLEMENTED BUT NOT TESTED ON TWO DEVICES |
| Seeing the partner's possessions | NOT IMPLEMENTED |
| Personal cars, bikes, garage | NOT IMPLEMENTED |
| Games City rides and booths | NOT IMPLEMENTED (name, gate and 10 indoor places only) |
| Phones and camera, luxury home, cooking, flights, adventures, cinema | NOT IMPLEMENTED |

Test on two iPhones: refresh both; check the names on the map; buy the same item on both; reopen and check each bag.
Previous version: `v6.0/index.html`.

## V6.0 — A Shared Life (2026-12-25)

Both phones must refresh the page (protocol changed).

| Feature | Status |
| --- | --- |
| Invite / accept / decline | IMPLEMENTED, REQUIRES TWO-DEVICE TEST |
| Hold hands and walk, hug, forehead kiss, dance, sit together | IMPLEMENTED, REQUIRES TWO-DEVICE TEST |
| Sleep on the same bed (rooms with a bed, not the hospital) | IMPLEMENTED, REQUIRES TWO-DEVICE TEST |
| Couple selfie with a saveable photo | PARTIALLY IMPLEMENTED (never tried on an iPhone) |
| Give a gift or a picked rose | IMPLEMENTED, REQUIRES TWO-DEVICE TEST |
| Feelings with face changes (12) | PARTIALLY IMPLEMENTED (simple faces, not 1,000) |
| Rose garden near our home | PROTOTYPE (simple shapes) |
| Castle, coast, forest, new regions | NOT IMPLEMENTED |

Checked only in a simulation with a stand-in 3D library: nothing has been rendered or seen.
Previous version: `v5.1/index.html`.

## Play together
1. Both open the game in Safari.
2. Player 1: type a nickname, **Create our world**, **Copy invite link**, send it.
3. Player 2: open the link, type a nickname, **Join world**.

## How the connection works
Positions are encrypted with a key taken from the invite code and relayed through the free public
server `broker.emqx.io`. It has no uptime guarantee. Keep the invite link private.

## Changelog
- Two-player mode: shared world, shared car with passenger seat, emotes, shared stars, lighthouse fireworks.
- First version: The Living Coast (single player).
- Elyn City: bridge from the island, streets, towers, park, café, Ferris wheel for two, traffic and pedestrians (tested by simulation only).
- V2.0 "The Living Universe": smooth passenger sync, seat switching, car doors/suspension/interior, inside camera, new characters, hair and glasses, four graphics profiles, reconnect handling. Both phones must run V2. Previous version kept in `v1/`.

## V2 test checklist (two iPhones, not yet run on real devices)
1. Both open the game and refresh. Title says V2.
2. One creates, the other joins: both show Together.
3. Walk and check both move smoothly.
4. Driver enters, partner presses Ride.
5. Drive and turn: partner stays in the seat.
6. Camera button: try Inside view.
7. Stop. Driver exits, partner presses Switch seat and drives.
8. Passenger cannot get out while moving.
9. Turn off internet for 10 seconds, turn it on: you reconnect.
10. Visit city, Ferris wheel, collect a star: both see it.
- V3.0 "The Living City": five enterable rooms (home, café, restaurant, clothing store, arcade), shared home objects, hats and trousers, Four in a Row. Both phones must run V3. V2 kept in `v2/`.

## Status (V3.0)
| Feature | Status |
|---|---|
| Enter/leave 5 buildings together | Implemented, needs real-device test |
| Home: TV, lights, wall colour, music, sofa | Implemented (bed, kitchen and garden are decoration or missing) |
| Café coffee, restaurant dishes | Prototype: no menu, money or eating animation |
| Clothing store | Partial: free changes, no purchases |
| Arcade: Four in a Row | Implemented (other cabinets are decoration) |
| Sports, racing, money, inventory, pets | Not implemented |

## Known limitations
- Public MQTT broker: no uptime guarantee.
- Traffic and pedestrians differ between phones.
- Music is not beat-synced between phones.
- Never measured on a real iPhone.
- V5.0 "The Real Open World": 16 districts, 156 new enterable buildings (161 doors), full map with search and shared navigation, coins, menus, shops and clothes, driver seat fix. Both phones must run V5. V3 kept in `v3/`.
  - Not implemented: aircraft, trains, ships, more car types, playable sports, pets.
  - Interiors come from shared templates with varied size, colour and layout; they are not hand-designed one by one.
  - Never rendered or measured on a real iPhone.

## V5.1 — العربية
- Arabic interface by default (right to left, Cairo font from Google Fonts), English as an option. Previous English-only build kept in `v5-en/`.

| Feature | Status |
|---|---|
| Arabic UI | IMPLEMENTED, REQUIRES TWO-DEVICE TEST |
| World, buildings, map, shopping | IMPLEMENTED in simulation, REQUIRES TWO-DEVICE TEST |
| Holding hands, hugging, shared sleeping, gifts, selfies | NOT IMPLEMENTED |
| More cars, garage, boats, trains, aircraft | NOT IMPLEMENTED |
| Amusement rides other than the Ferris wheel | NOT IMPLEMENTED |
| Arcade games other than Four in a Row, sports matches | NOT IMPLEMENTED |
| Pets | NOT IMPLEMENTED |
