import sys
sys.path.insert(0, "agents/posters_v2/scratch")
from wp import stage, record
OL = "tt0667859,tt0667874,tt0667880,tt0667882,tt0667917,tt0667936,tt0667938,tt0667948,tt0667979,tt0667984,tt0667997"
jobs = [
 ("tt0247082", "en", "CSI_Crime_Scene_Investigation_-_The_Complete_1st_Season_On_DVD.jpg", "CSI season 1 DVD cover, en.wikipedia", "From the en season 1 article"),
 ("tt16026746", "en", "X-Men_'97_season_1_poster.jpg", "X-Men '97 season 1 poster, en.wikipedia", ""),
 ("tt0708892", "sr", "Војаџер_-_прва_сезона_(омот).JPG", "Voyager season 1 DVD cover, sr.wikipedia", "Small original (178x238), box photographed at an angle"),
 ("tt0394914", "en", "Star_Trek_Voyager_season_4_dvd.jpg", "Voyager season 4 DVD cover, en.wikipedia (used as series cover)", "No season 7 cover found; the only portrait Voyager covers are season 1 (sr, small) and season 4 (en)"),
 (OL, "ru", "Outer_Limits_2.jpg", "The Outer Limits (1995) DVD cover, ru.wikipedia", "Series-level cover; small original (180x255); no season covers on any wiki"),
 ("tt3843168", "fi", "Z_Nation_tv-series_poster.jpg", "Z Nation series poster, fi.wikipedia", ""),
 ("tt0283203", "ru", "Mutant_X.jpg", "Mutant X cast poster with title, ru.wikipedia", "Ratio 0.85 (slightly wider than 0.8) but a real key-art poster, much better than the logo"),
]
for ids, site, name, what, note in jobs:
    stage(ids.split(","), site, name, what, note)
record("tt0466391", "keep", "", "No poster of the 2005 TV film found on any wiki (en has only a comic-book cover of Painkiller Jane #1 and title cards)")
record("tt1332653", "keep", "", "Only the 2009 title card exists; the Commons Triffids posters are of the 1962 film")
