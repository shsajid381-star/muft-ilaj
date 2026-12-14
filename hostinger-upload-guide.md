# Muft Ilaj website: Hostinger par upload karne ka tareeqa

**File:** `muft-ilaj-hostinger.zip` (1.3 MB). Is mein poori website hai: `index.html`, `guides/` (150 guide pages), `img/` (photos), `robots.txt`, `sitemap.xml`, `.htaccess` aur `404.html`.

## Hissa 1: Temporary domain par website chalana

1. **hpanel.hostinger.com** par login karein. **Websites** mein jayein aur apni hosting ke saamne **Dashboard / Manage** dabayein.
   (Agar abhi koi website nahin bani to **Add Website → Empty website / Skip** chunein. Hostinger khud ek temporary domain de deta hai jo `....hostingersite.com` jaisa hota hai.)
2. Aap ka temporary domain: **memorable-darkred-ostrich-95.hostingersite.com**. Yeh zip isi domain ke liye bani hai (sitemap aur canonical links sahi hain).

**Aasan raasta:** agar Hostinger "How do you want to set up your website?" pooche, to **Upload website files** chunein, `muft-ilaj-hostinger.zip` dein aur **Continue** dabayein. Hostinger khud zip khol dega. Phir seedha step 9 par jayein. Agar yeh option kaam na kare to neeche wala File Manager ka tareeqa use karein.
3. Left menu mein **Files → File Manager** kholein. **public_html** folder mein jayein.
4. Agar `public_html` mein Hostinger ki `default.php` ya purani `index.php` file ho to use **delete** kar dein (warna wohi page khulega).
5. Upar **Upload** (upar teer ka nishan) dabayein → **File** → `muft-ilaj-hostinger.zip` chunein.
6. Upload ke baad zip par **right-click → Extract** karein. Jab poochay kahan, to `.` ya khaali chhor dein taake files **seedhi `public_html` ke andar** aayein (kisi naye folder mein nahin).
7. Check karein: `public_html` ke andar seedha `index.html`, `guides`, `img`, `robots.txt`, `sitemap.xml` nazar aayein. `.htaccess` chhupi file hai, File Manager settings mein "Show hidden files" se dikhegi.
8. Zip file ko `public_html` se delete kar dein.
9. Browser mein temporary domain kholein. Website aa jaye gi. Ek guide bhi khol kar dekhein, maslan `.../guides/dhq-hospital.html`.
10. **Security → SSL** mein jaa kar SSL (free) on karein, phir **Force HTTPS** on karein.

## Hissa 2: Baad mein asal domain lagana

1. Domain khareedein (Hostinger se ya kisi aur se, maslan `muftilaj.pk`).
2. hPanel mein website ke **Dashboard → Domain / Connect domain / Change domain** mein naya domain likhein.
   - Domain Hostinger se liya hai to yeh khud jur jata hai.
   - Kisi aur company se liya hai to wahan **nameservers** badal kar Hostinger wale likhein (hPanel jo dikhaye, aam tor par `ns1.dns-parking.com` aur `ns2.dns-parking.com`). Is mein kuch ghante se 24 ghante lag sakte hain.
3. Naye domain par **SSL** on karein.
4. **Mujhe naya domain bhej dein.** Main `build.py` mein sirf ek line (`BASE_URL`) badal kar nayi zip de dunga. Saath mein purane temporary domain se naye domain par 301 redirect bhi daal dunga.
5. Nayi zip ko Hissa 1 ke steps 3 se 8 ki tarah `public_html` mein extract karein (purani files replace ho jayengi).
6. **Google Search Console** (search.google.com/search-console) mein domain add karein aur `https://<naya-domain>/sitemap.xml` submit karein.

## Zaroori baatein

- Hostinger ka password ya login kisi ko na dein, mujhe bhi nahin. Upload aap khud karein.
- Website mein koi naya hospital ya guide add ho to nayi zip bana kar yehi steps dobara karne hain.
- Koi page na khule to File Manager mein dekhein ke files `public_html/public_html/...` ya kisi doosre folder mein to nahin chali gayin.

---
*Technical (developer ke liye):* `hosting/build.py` → `website/public` copy karta hai, har HTML mein `<link rel="canonical">` aur `og:url` daalta hai, `sitemap.xml`, `robots.txt`, `.htaccess` (gzip, cache, 404, optional 301), `404.html` banata hai, aur zip likhta hai. Domain badalne ke liye sirf `BASE_URL` (aur `OLD_URL`) badlein aur `python3 build.py` chalayein. Andar ke saare links relative hain, is liye site kisi bhi domain par chalti hai.
