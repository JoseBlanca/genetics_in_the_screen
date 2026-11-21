import sys
sys.path.insert(0, "agents/posters_v2/scratch")
from wp import stage
jobs = [
 ("tt3181550", "az", "The_Simpsons.jpg", "Simpsons series poster (family), az.wikipedia", "No portrait season 25 cover (en season 25 cover is square, 280x280)"),
 ("tt2005612", "be", "Futurama_title.jpg", "Futurama series poster, be.wikipedia", "No season 7 cover found"),
 ("tt0519432", "ru", "Batman_Beyond.jpg", "Batman Beyond season 2 DVD cover, ru.wikipedia", ""),
 ("tt0204993", "sr", "Crni_anđeo.jpg", "Dark Angel DVD cover, sr.wikipedia", "az.wikipedia has a season 1 DVD cover too"),
 ("tt0832421", "ar", "Star_Trek_The_Animated_Series.jpg", "TAS DVD cover, ar.wikipedia", "Small original (200x260)"),
 ("tt0065228", "ca", "Yawar_mallku_la_sangre_del_condor.jpg", "Original Bolivian poster (Yawar Mallku), ca.wikipedia", ""),
 ("tt0760437", "hy", "Բեն_10.JPG", "Ben 10 season 1 DVD cover, hy.wikipedia", ""),
 ("tt0756509", "ru", "Kyle_XY_2006-2009.jpg", "Kyle XY series poster, ru.wikipedia", ""),
 ("tt0804484", "he", "Foundation_-_TV_series_promotional_poster.jpg", "Foundation series poster, he.wikipedia", ""),
 ("tt0289800", "sr", "Zabranjena_ljubav.jpg", "O Clone DVD cover, sr.wikipedia", ""),
 ("tt0813715", "ro", "Eroii.jpg", "Heroes season 1 poster, ro.wikipedia", ""),
 ("tt0289043", "az", "28_Days_Later_poster.jpg", "Theatrical poster, az.wikipedia", "en.wikipedia now carries the UK quad"),
 ("tt2085059_eps", None, None, None, None),
 ("tt1190634", "pt", "The_Boys_(série_de_televisão).webp", "The Boys key-art poster, pt.wikipedia", ""),
 ("tt10436228", "uk", "Табір_Крейдового_періоду.png", "Series poster, uk.wikipedia", ""),
 ("tt10148174", "uk", "Ходячі_мерці-_Світ_за_межами.jpg", "Series poster, uk.wikipedia", "Small original (182x268)"),
 ("tt1334260", "ca", "Never_let_me_go.jpg", "Theatrical poster, ca.wikipedia", ""),
 ("tt1725795", "ms", "7AUMARIVU2.JPG", "Theatrical poster, ms.wikipedia", ""),
 ("tt2234222", "ru", "2013_Тёмное_дитя.jpg", "Orphan Black season poster, ru.wikipedia", ""),
 ("tt3250026", "ru", "Zoo_season_3_poster.jpg", "Zoo season 3 poster, ru.wikipedia", "fa.wikipedia's portrait image is the novel's cover, not used"),
 ("tt2431438", "fi", "Sense8_tv-series_poster.jpg", "Sense8 series poster, fi.wikipedia", ""),
 ("tt9849210", "he", "Biohackers.jpg", "Biohackers series poster, he.wikipedia", ""),
 ("tt9814116", "ru", "Brave_New_World_2020.jpg", "Series poster, ru.wikipedia", "zh.wikipedia has another portrait poster"),
 ("tt6917250", "zh", "Duel_2017.jpg", "Korean series poster, zh.wikipedia", ""),
 ("tt2246837", "fa", "Maattrraan.jpg", "Theatrical poster, fa.wikipedia", ""),
]
for ids, site, name, what, note in jobs:
    if ids == "tt2085059_eps":
        stage(["tt5709234", "tt5710974"], "fi", "Black_Mirror_tv-series_poster.jpg", "Black Mirror series poster, fi.wikipedia", "No series 3/4 posters found; text-only poster")
        continue
    stage(ids.split(","), site, name, what, note)
