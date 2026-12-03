# PassAudit web demo / نسخة المتصفح

**English**
A browser version of PassAudit. It runs fully on the user's device, nothing is sent to a server.
Open `index.html` directly in a browser, no build step.

- `index.html` page structure
- `style.css` dark cyber theme
- `engine.js` check and generate logic (JavaScript port)
- `app.js` UI (inputs, results, copy button, background)

**Important:** `engine.js` mirrors the Python logic in `src/passaudit/` (strength and passphrase). It is a separate copy.
If you change the Python rules (word lists, penalties, scoring, labels), make the same change in `engine.js`, and the other way around.
Check both with the same inputs. Example: `P@ssw0rd123` should give 49/100 (fair) and 72.3 bits in both.
The Arabic text for labels and issues is in `app.js`.

**بالعربي**
نسخة المتصفح من PassAudit. بتشتغل كلها على جهازك ومفيش حاجة بتتبعت لسيرفر.
افتح `index.html` مباشرة في المتصفح، من غير أي build.

- `index.html` هيكل الصفحة
- `style.css` الستايل
- `engine.js` منطق الفحص والتوليد (نسخة JavaScript)
- `app.js` الواجهة (الحقول والنتيجة وزرار النسخ والخلفية)

**مهم:** ملف `engine.js` نسخة منفصلة بتطابق منطق Python في `src/passaudit/` (الـstrength والـpassphrase).
أي تعديل في قواعد Python (قوائم الكلمات، الخصومات، الدرجات، التسميات) لازم يتعمل نفسه في `engine.js`، والعكس.
جرّب الاتنين بنفس المدخلات. مثال: `P@ssw0rd123` المفروض تطلع 49/100 (متوسطة) و72.3 بت في الاتنين.
نصوص العربي بتاعة التسميات والملاحظات في `app.js`.
