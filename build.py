#!/usr/bin/env python3
"""Canvearth の公開サイト（GitHub Pages）を作る。Prism のサイト（NISHIMURA-FUTURE-WORKS/prism）と同じ作り。
お問い合わせフォームの URL は FORM_URL の1か所だけ。フォームを作ったら置き換えて、python3 build.py を実行する。"""
import os
ROOT = os.path.dirname(os.path.abspath(__file__))
FORM_URL = "https://forms.gle/T4PCbF4wgfGm6YdN8"
ENACTED_JA = "2026年12月3日"
ENACTED_EN = "December 3, 2026"

MARK = '''<svg class="brand-mark" viewBox="0 0 32 32" aria-hidden="true" focusable="false">
  <circle cx="16" cy="16" r="11" fill="#B3D3EE"/>
  <path d="M9 13c3-2 6 0 8-1s4-3 6-1c1 3-2 5-4 6s-5 1-7 3-4 1-4-2 0-3 1-5z" fill="#F3F0E3"/>
  <circle cx="16" cy="16" r="11" fill="none" stroke="#FFFFFF" stroke-opacity="0.7" stroke-width="1.2"/>
  <line x1="19" y1="9" x2="19" y2="20" stroke="#0B0D17" stroke-width="1.4"/>
  <path d="M19.5 9h6l-1.5 2 1.5 2h-6z" fill="#E0662A" stroke="#FFFFFF" stroke-width="0.6"/>
</svg>'''

def page(lang, depth, title, lead, body, current, alt_href, alt_label, description):
    up = "../" * depth
    nav_ja = [("", "トップ"), ("privacy/", "プライバシーポリシー"), ("support/", "サポート"), ("contact/", "お問い合わせ")]
    nav_en = [("", "Home"), ("privacy/en/", "Privacy Policy"), ("support/#en", "Support"), ("contact/", "Contact")]
    nav = nav_ja if lang == "ja" else nav_en
    links = "\n    ".join(
        f'<a href="{up}{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in nav)
    lang_switch = (f'<span aria-current="page" lang="ja">日本語</span>\n        <a href="{alt_href}" lang="en" hreflang="en">English</a>'
                   if lang == "ja" else
                   f'<a href="{alt_href}" lang="ja" hreflang="ja">日本語</a>\n        <span aria-current="page" lang="en">English</span>') if alt_href else ""
    skip = "本文へ移動" if lang == "ja" else "Skip to content"
    owner = "西村未来製作所" if lang == "ja" else "NISHIMURA FUTURE WORKS"
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="no-referrer">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#1C2A5A">
<meta name="description" content="{description}">
<title>{title} | Canvearth</title>
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<a class="skip-link" href="#main">{skip}</a>
<header class="site-header">
  <div class="header-inner">
    <div class="header-bar">
      <a class="brand" href="{up}">
        {MARK}
        <span>Canvearth</span>
      </a>
      <nav class="lang-switch" aria-label="言語 / Language">
        {lang_switch}
      </nav>
    </div>
    <h1 class="page-title">{title}</h1>
    <p class="page-lead">{lead}</p>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <nav aria-label="{'サイト内のリンク' if lang == 'ja' else 'Site links'}">
    {links}
  </nav>
  <p>&copy; 2026 {owner}</p>
</footer>
</body>
</html>
'''

PRIVACY_JA = f'''  <p class="small">制定日：{ENACTED_JA}</p>
  <section class="summary" aria-labelledby="summary-title">
    <h2 id="summary-title">要点</h2>
    <ul>
      <li>本アプリは、写真そのもの（画像）を保存しません。<strong>写真ライブラリへの参照だけ</strong>を、お使いの iPhone の中に保存します。</li>
      <li>開発者のサーバーはありません。写真、位置情報、メモを開発者や第三者に送ることはありません。</li>
      <li>国や都市の名前を調べるために、場所の座標を <strong>Apple の地図サービス</strong>に送ります。</li>
      <li>広告、解析（アクセス解析・利用状況の計測）、トラッキングは使っていません。iPhone の現在地も使いません。</li>
    </ul>
  </section>
  <p>西村未来製作所（以下「開発者」）は、iOS アプリ「Canvearth」とその共有機能（以下あわせて「本アプリ」）で扱う情報について、以下のとおり定めます。</p>
  <nav class="toc" aria-labelledby="toc-title">
    <p id="toc-title">目次</p>
    <ol>
      <li><a href="#data">本アプリが扱う情報と保存場所</a></li>
      <li><a href="#photos">写真ライブラリ</a></li>
      <li><a href="#maps">Apple の地図サービス</a></li>
      <li><a href="#urls">URL のプレビュー</a></li>
      <li><a href="#share">共有</a></li>
      <li><a href="#no-collection">外部への送信・広告・解析・トラッキング</a></li>
      <li><a href="#crash">クラッシュの情報</a></li>
      <li><a href="#delete">データの削除</a></li>
      <li><a href="#inquiry">お問い合わせで受け取る情報</a></li>
      <li><a href="#children">お子さまの利用</a></li>
      <li><a href="#changes">このポリシーの変更</a></li>
      <li><a href="#contact">お問い合わせ先</a></li>
    </ol>
  </nav>
  <section aria-labelledby="data">
    <h2 id="data">1. 本アプリが扱う情報と保存場所</h2>
    <p>本アプリは、次の情報をお使いの iPhone の中に保存します。</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th scope="col">情報</th><th scope="col">内容</th></tr></thead>
        <tbody>
          <tr><th scope="row">写真への参照</th><td>写真ライブラリの写真の識別子、撮影日時、写真に記録された撮影地の座標、縦横のピクセル数</td></tr>
          <tr><th scope="row">場所</th><td>場所の名前、座標、カテゴリ、国と都市の名前、メモ</td></tr>
          <tr><th scope="row">URL</th><td>登録した URL、プレビューのタイトルとサイト名、プレビュー画像（縮小したもの）、訪問日</td></tr>
          <tr><th scope="row">設定</th><td>地球儀の最初の向き、共有で位置情報を含めるか、プレビューを取得するか など</td></tr>
        </tbody>
      </table>
    </div>
    <ul>
      <li><strong>保存場所</strong>：iPhone の中の、本アプリだけが使える保存場所です。共有機能から本アプリへ URL を受け渡すときだけ、本アプリと共有機能が使える共有の保存場所（App Group）を一時的に使います。</li>
      <li><strong>iCloud での同期</strong>：現在のバージョンには、ほかの端末と同期する機能はありません。</li>
      <li><strong>iPhone のバックアップ</strong>：iPhone 本体のバックアップを使っている場合、本アプリのデータもバックアップに含まれることがあります（プレビュー画像は含めません）。開発者がその内容を見ることはできません。</li>
      <li>本アプリを削除すると、iPhone の中のデータも消えます。写真ライブラリの写真は消えません。</li>
    </ul>
  </section>
  <section aria-labelledby="photos">
    <h2 id="photos">2. 写真ライブラリ</h2>
    <ul>
      <li>写真ライブラリへのアクセスは、写真を地球儀に登録するため、また登録した写真を表示するためだけに使います。</li>
      <li>写真の画像は、表示している間だけ iPhone の中で読み込みます。本アプリの中にコピーして保存することはありません。</li>
      <li>「選択した写真のみ」のアクセスにも対応しています。アクセスの範囲は、iPhone の 設定 › プライバシーとセキュリティ › 写真 › Canvearth からいつでも変更できます。</li>
    </ul>
  </section>
  <section aria-labelledby="maps">
    <h2 id="maps">3. Apple の地図サービス</h2>
    <p>国と都市の名前を調べるため、近くのお店や観光地の候補を出すため、場所の名前で検索するために、本アプリは Apple の地図サービス（MapKit）に次の情報を送ります。</p>
    <ul>
      <li>写真の撮影地や、指定した場所の座標</li>
      <li>場所の検索に入力した文字</li>
    </ul>
    <p>写真の画像、写真の識別子、URL、撮影日時、メモは送りません。Apple による情報の取り扱いは、Apple のプライバシーポリシーをご覧ください。</p>
  </section>
  <section aria-labelledby="urls">
    <h2 id="urls">4. URL のプレビュー</h2>
    <ul>
      <li>URL を入力したときや、ほかのアプリから共有したとき（保存する前を含みます）、タイトルと画像を表示するために、本アプリはお使いの iPhone からその URL の先のページ（転送先と画像の配信元を含む）に直接アクセスします。</li>
      <li>アプリの 設定 › URL のプレビューを取得 をオフにすると、このアクセスをしません。URL は保存できます。</li>
    </ul>
  </section>
  <section aria-labelledby="share">
    <h2 id="share">5. 共有</h2>
    <ul>
      <li>写真を共有するときは、初期設定では写真から位置情報と撮影日時を外してから共有します。設定で、位置情報を含めて共有することもできます。</li>
      <li>共有先は、お客さまが選んだアプリやサービスです。</li>
    </ul>
  </section>
  <section aria-labelledby="no-collection">
    <h2 id="no-collection">6. 外部への送信・広告・解析・トラッキング</h2>
    <ul>
      <li>本アプリは、上の情報を開発者のサーバーや第三者に送りません（開発者はサーバーを持っていません）。3. と 4. の通信だけを行います。</li>
      <li>広告、解析ツール、トラッキングのための仕組み（他社の SDK を含む）は組み込んでいません。広告識別子（IDFA）も使いません。</li>
      <li>iPhone の現在地は使いません。位置情報の許可も求めません。</li>
      <li>本アプリの動作記録（ログ）は iPhone の中だけに残り、写真の識別子、URL、メモは記録しません。</li>
    </ul>
  </section>
  <section aria-labelledby="crash">
    <h2 id="crash">7. クラッシュの情報</h2>
    <p>iPhone の 設定 › プライバシーとセキュリティ › 解析と改善 で「App デベロッパと共有」をオンにしている場合、本アプリが強制終了したときの情報が、Apple を通じて開発者に提供されることがあります。開発者は不具合を直すためだけに使います。</p>
  </section>
  <section aria-labelledby="delete">
    <h2 id="delete">8. データの削除</h2>
    <ul>
      <li>場所、写真への参照、URL は、それぞれ削除できます。</li>
      <li>アプリの 設定 › すべての記録を消す で、本アプリの記録をすべて削除できます。元には戻せません。写真ライブラリの写真は消えません。</li>
      <li>開発者はお客さまのデータを持っていないため、開発者の側で削除するデータはありません。</li>
    </ul>
  </section>
  <section aria-labelledby="inquiry">
    <h2 id="inquiry">9. お問い合わせで受け取る情報</h2>
    <p>お問い合わせは、ウェブのフォーム（Google フォーム）で受け付けます。入力されたメールアドレスとお問い合わせの内容は、返信と不具合の調査・改善のためだけに使い、法令にもとづく場合を除き第三者に提供しません。フォームの情報は Google のサービスに保存されます。対応に必要な間だけ保管し、削除のご依頼にも応じます。</p>
  </section>
  <section aria-labelledby="children">
    <h2 id="children">10. お子さまの利用</h2>
    <p>本アプリは、お子さまを含むどなたからも個人情報を集めません。</p>
  </section>
  <section aria-labelledby="changes">
    <h2 id="changes">11. このポリシーの変更</h2>
    <p>機能の追加（たとえば iCloud での同期）や法令の変更にあわせて、このポリシーを変更することがあります。変更するときは、このページを更新し、ページ上部の日付を改めます。</p>
  </section>
  <section aria-labelledby="contact">
    <h2 id="contact">12. お問い合わせ先</h2>
    <p>西村未来製作所<br><a href="../contact/">お問い合わせフォームを開く</a></p>
  </section>'''

PRIVACY_EN = f'''  <p class="small">Effective: {ENACTED_EN}</p>
  <section class="summary" aria-labelledby="summary-title">
    <h2 id="summary-title">Summary</h2>
    <ul>
      <li>The App does not store your photos. It stores <strong>only references</strong> to photos in your Photos library, on your iPhone.</li>
      <li>We have no servers. We never send your photos, locations, or notes to us or to third parties.</li>
      <li>To look up country and city names, the App sends place coordinates to <strong>Apple Maps</strong>.</li>
      <li>No ads, no analytics, no tracking. The App does not use your iPhone’s current location.</li>
    </ul>
  </section>
  <p>NISHIMURA FUTURE WORKS (“we”) explains how the iOS app “Canvearth” and its share extension (together, the “App”) handle information.</p>
  <section aria-labelledby="data">
    <h2 id="data">1. Information the App stores</h2>
    <p>The App stores the following on your iPhone: references to photos (identifiers, capture date, the location recorded in the photo, pixel size); places (name, coordinates, category, country and city names, notes); URLs (the URL, preview title and site name, a downscaled preview image, visit date); and settings.</p>
    <ul>
      <li>Data is kept in storage that only the App can use. A shared App Group container is used only to pass URLs from the share extension to the App.</li>
      <li>This version does not sync between devices. Your iPhone backup may include the App’s data (except preview images). We cannot see it.</li>
      <li>Deleting the App deletes its data. Photos in your library are never deleted.</li>
    </ul>
  </section>
  <section aria-labelledby="photos">
    <h2 id="photos">2. Photos library</h2>
    <p>Access to your Photos library is used only to add photos to the globe and to show them. Images are loaded only while shown and are never copied into the App. Limited access is supported; you can change it in Settings › Privacy &amp; Security › Photos › Canvearth.</p>
  </section>
  <section aria-labelledby="maps">
    <h2 id="maps">3. Apple Maps</h2>
    <p>To find country and city names, suggest nearby places, and search places by name, the App sends coordinates of photo locations or places you choose, and the text you type in place search, to Apple Maps (MapKit). It never sends images, photo identifiers, URLs, capture dates, or notes. Apple’s privacy policy applies to Apple’s handling.</p>
  </section>
  <section aria-labelledby="urls">
    <h2 id="urls">4. URL previews</h2>
    <p>When you enter a URL or share one from another app (including before you save it), the App connects from your iPhone directly to that page (including redirects and image hosts) to get its title and image. Turn off “Fetch Link Previews” in the App’s settings to stop this. You can still save URLs.</p>
  </section>
  <section aria-labelledby="share">
    <h2 id="share">5. Sharing</h2>
    <p>By default, the App removes location and capture date from photos before sharing. You can choose to include location in settings. You choose where to share.</p>
  </section>
  <section aria-labelledby="no-collection">
    <h2 id="no-collection">6. No collection, ads, analytics, or tracking</h2>
    <p>The App sends none of the information above to us or third parties; it communicates only as described in 3 and 4. It contains no ad, analytics, or tracking SDKs, does not use the IDFA, and does not ask for location permission. Logs stay on your iPhone and never include photo identifiers, URLs, or notes.</p>
  </section>
  <section aria-labelledby="crash">
    <h2 id="crash">7. Crash information</h2>
    <p>If “Share With App Developers” is on in Settings › Privacy &amp; Security › Analytics &amp; Improvements, crash information may be provided to us through Apple. We use it only to fix bugs.</p>
  </section>
  <section aria-labelledby="delete">
    <h2 id="delete">8. Deleting data</h2>
    <p>You can delete places, photo references, and URLs one by one, or delete everything in Settings › Erase All Records. This cannot be undone. Photos in your library are not deleted. We hold none of your data.</p>
  </section>
  <section aria-labelledby="inquiry">
    <h2 id="inquiry">9. Inquiries</h2>
    <p>We accept inquiries through a Google Form. Your email address and message are used only to reply and to fix problems, are not shared except as required by law, are stored by Google, and are kept only as long as needed. We delete them on request.</p>
  </section>
  <section aria-labelledby="children">
    <h2 id="children">10. Children</h2>
    <p>The App does not collect personal information from anyone, including children.</p>
  </section>
  <section aria-labelledby="changes">
    <h2 id="changes">11. Changes</h2>
    <p>We may update this policy, for example when adding sync. We will update this page and its date.</p>
  </section>
  <section aria-labelledby="contact">
    <h2 id="contact">12. Contact</h2>
    <p>NISHIMURA FUTURE WORKS<br><a href="../../contact/">Open the contact form</a></p>
  </section>'''

INDEX = '''  <p>Canvearth は、旅先で撮った写真と、お店や観光地の URL を、3D の地球儀に立てた旗にまとめる iPhone アプリです。写真はアプリにコピーせず、写真ライブラリへの参照だけを保存します。</p>
  <p lang="en">Canvearth links your travel photos and URLs to flags on a 3D globe. Photos stay in your library; the App stores only references.</p>
  <ul>
    <li><a href="privacy/">プライバシーポリシー</a> / <a href="privacy/en/">Privacy Policy</a></li>
    <li><a href="support/">サポート / Support</a></li>
    <li><a href="contact/">お問い合わせ / Contact</a></li>
  </ul>'''

SUPPORT = '''  <section aria-labelledby="faq-ja">
    <h2 id="faq-ja">よくある質問</h2>
    <h3>写真はアプリに保存されますか</h3>
    <p>保存されません。写真ライブラリへの参照だけを保存します。写真ライブラリから写真を消すと、アプリでは「見つかりません」と表示されます。</p>
    <h3>位置情報のない写真を登録できますか</h3>
    <p>できます。場所の名前で検索するか、地図で指定するか、同じ日の近い時刻の写真の場所から選べます。</p>
    <h3>機種変更したら写真のリンクは消えますか</h3>
    <p>iCloud 写真を使っていれば、新しい iPhone で自動で付け直します。付け直せなかった写真は、候補から選ぶか、手で選び直せます。</p>
    <h3>共有した写真に位置情報は残りますか</h3>
    <p>初期設定では、位置情報と撮影日時を外して共有します。</p>
  </section>
  <section aria-labelledby="faq-en" id="en" lang="en">
    <h2 id="faq-en">FAQ</h2>
    <h3>Does the App store my photos?</h3>
    <p>No. It stores only references to photos in your library.</p>
    <h3>Can I add photos without location?</h3>
    <p>Yes. Search for a place, pick it on the map, or use a photo taken nearby on the same day.</p>
    <h3>What happens when I change iPhones?</h3>
    <p>With iCloud Photos, links are restored automatically. Any that can’t be restored can be chosen from candidates or picked again.</p>
    <h3>Do shared photos include my location?</h3>
    <p>By default, location and capture date are removed before sharing.</p>
  </section>
  <p>解決しないときは <a href="../contact/">お問い合わせ</a> へ。/ Still need help? <a href="../contact/">Contact us</a>.</p>'''

CONTACT = f'''  <!-- お問い合わせフォームの URL はこのサイトでは build.py の FORM_URL の1か所だけ。 -->
  <p>お問い合わせは、Google フォームで受け付けています。日本語・英語のどちらでもかまいません。iPhone の機種と iOS のバージョン、Canvearth のバージョン、何をしたときにどうなったかを書いていただくと、調べるのが早くなります。写真や位置情報など、必要のない個人的な情報は書かないでください。</p>
  <p lang="en">We accept inquiries through Google Forms, in English or Japanese. Please include your iPhone model, iOS version, Canvearth version, and what happened. Please don’t include personal information that isn’t needed, such as photos or locations.</p>
  <p><a class="button" href="{FORM_URL}">フォームを開く / Open the form</a></p>
  <p class="small">Google のページが開きます。Opens a Google page.</p>'''

def write(rel, html):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(html)

write("index.html", page("ja", 0, "Canvearth", "旅の写真を、地球儀の旗に。", INDEX, "", "privacy/en/", "English", "旅の写真と URL を 3D の地球儀にまとめる iPhone アプリ「Canvearth」。"))
write("privacy/index.html", page("ja", 1, "プライバシーポリシー", "iOS アプリ「Canvearth」で扱う情報について", PRIVACY_JA, "privacy/", "en/", "English", "iOS アプリ「Canvearth」のプライバシーポリシーです。"))
write("privacy/en/index.html", page("en", 2, "Privacy Policy", "How the iOS app “Canvearth” handles information", PRIVACY_EN, "privacy/en/", "../", "日本語", "Privacy Policy for the iOS app Canvearth."))
write("support/index.html", page("ja", 1, "サポート / Support", "Canvearth のよくある質問 / FAQ", SUPPORT, "support/", None, None, "Canvearth のサポートとよくある質問。"))
write("contact/index.html", page("ja", 1, "お問い合わせ / Contact", "西村未来製作所 / NISHIMURA FUTURE WORKS", CONTACT, "contact/", None, None, "Canvearth へのお問い合わせ。"))
print("built")
