import sys
sys.path.insert(0, "agents/posters_v2/scratch")
from wp import record
NF = "No article image or poster on any Wikipedia language, Wikidata or Commons"
for i in ["tt0003890", "tt0096584", "tt0289658", "tt0290884", "tt1151928", "tt1169424", "tt2078744", "tt2903538", "tt3977848", "tt4209174", "tt6316816"]:
    record(i, "none_found", "", NF + (" (en infobox shows only a photo of D. W. Griffith)" if i == "tt0003890" else ""))
for i in ["tt0080859", "tt1805236", "tt7638994"]:
    record(i, "none_found", "", "No Wikidata item for this IMDb ID; no file found by search")
record("tt0305011", "none_found", "", "Only a wide logo (Clone High Logo.png, 7.7:1) and a landscape cast promo (en: Clone_High_Cast_Promo.jpg, 365x273) exist")
record("tt0388629", "keep", "", "No anime poster/DVD cover on any wiki; only manga volume covers (e.g. ka.wikipedia One_Piece,_Volume_61_Cover_(Japanese).jpg, portrait) - could be used if a manga cover is acceptable")
record("tt0482856", "keep", "", "Only the title card exists (en, ar)")
for i in ["tt0708518", "tt0708527", "tt0708606"]:
    record(i, "keep", "", "No DS9 season covers or series poster on any wiki (no en season articles; de/fr/it/hu season articles carry no image). Portrait alternative: season 5 cast promo photo https://en.wikipedia.org/wiki/File:ST_DS9_Season_Five_Cast.jpg (272x366) - an actor group photo, not staged")
record("tt0706330", "keep", "", "Only the Year 1 title screen and a cast photo (en: S99Cast.jpg, 282x353, ratio 0.8) exist; cast photo not staged")
record("tt10016724", "keep", "", "Only the en title card exists")
record("tt1321713", "keep", "", "Only the wide title logo exists (en, pt)")
record("tt3847626", "keep", "", "Only the en intertitle exists")
