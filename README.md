# Last Airport: Survival — Gizlilik Politikası / Privacy Policy

Metinler 6 dilde: `tr.md`, `en.md`, `de.md`, `es.md`, `fr.md`, `pt.md` (Brezilya Portekizcesi).

`index.html` siteye yüklenecek tek sayfadır (6 dil geçişli; `#tr`, `#en`, `#de`, `#es`, `#fr`, `#pt` ile doğrudan açılır). Sitede **gizlilik.html** adıyla, hizmet şartları sayfası (**sartlar.html**, last-hizmet reposu) ile aynı klasöre koyun; sayfalar birbirine bu adlarla bağlantı verir.

GitHub Pages: https://erenfrt.github.io/last-privacy/ ve https://erenfrt.github.io/last-hizmet/ birbirine link verir (`pages` seçeneği). Kendi siteniz için `pages` olmadan üretin, o zaman dosya adlarıyla link verir.

Metin değişince önce .md dosyaları güncellenir, sonra sayfa yeniden üretilir:

    pip install markdown
    python3 build.py . gizlilik index.html pages
