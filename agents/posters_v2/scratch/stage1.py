import sys
sys.path.insert(0, "agents/posters_v2/scratch")
from wp import stage
jobs = [
 ("tt0533431", "Buffy_Season_(2).jpg", "Buffy season 2 DVD cover"),
 ("tt1205439", "Doctor_Who_Series_4.jpg", "Doctor Who series 4 cover"),
 ("tt0582444", "Frasier_S10_DVD.jpg", "Frasier season 10 DVD cover"),
 ("tt1375588", "Fringe_S1_BLU_early.jpg", "Fringe season 1 Blu-ray cover"),
 ("tt1461321,tt1537135", "Fringe_s2_BD.jpg", "Fringe season 2 Blu-ray cover"),
 ("tt0584424", "Futurama_Volume_2.png", "Futurama season 2 (Volume 2) DVD cover"),
 ("tt0584444", "Futurama_Volume_4.png", "Futurama season 4 (Volume 4) DVD cover"),
 ("tt0684152", "Red_Dwarf_IV_DVD_cover.jpg", "Red Dwarf IV DVD cover"),
 ("tt0702930", "Smallville_s2.jpg", "Smallville season 2 DVD cover"),
 ("tt0705894", "South_Park_Season_1.jpg", "South Park season 1 DVD cover"),
 ("tt0572236", "StarTrekEnterprise_Season_3.jpg", "Enterprise season 3 cover"),
 ("tt0572174,tt0572179,tt0572193,tt0572203,tt0572248", "Star_Trek_ENT_S4_Blu_ray.jpg", "Enterprise season 4 Blu-ray cover"),
 ("tt0708837,tt0708838", "Star_Trek_TNG_S2_Blu_Ray.jpg", "TNG season 2 Blu-ray cover"),
 ("tt0708806", "Star_Trek_TNG_S5_Blu_Ray.jpg", "TNG season 5 Blu-ray cover"),
 ("tt0708767", "Star_Trek_The_Next_Generation_-_Season_Six_Blu-ray_Cover.jpg", "TNG season 6 Blu-ray cover"),
 ("tt0708447", "Star_Trek_The_Original_Series_season_1.png", "TOS season 1 cover"),
 ("tt0709238", "SGAseas2.jpg", "Stargate Atlantis season 2 DVD cover"),
 ("tt0709149", "Stargate_SG-1_Season_9.jpg", "Stargate SG-1 season 9 DVD cover"),
 ("tt0701092", "The_Simpsons_season_11.jpg", "Simpsons season 11 DVD cover"),
 ("tt0763041", "The_Simpsons_season_14.jpg", "Simpsons season 14 DVD cover"),
 ("tt0751116,tt0751224", "The_X-Files_Season_1.jpg", "X-Files season 1 DVD cover"),
 ("tt0751093,tt0751114", "The_X-Files_Season_2.jpg", "X-Files season 2 DVD cover"),
 ("tt0751135,tt0751137", "The_X-Files_Season_4.jpg", "X-Files season 4 DVD cover"),
 ("tt0751232", "The_X-Files_Season_5.jpg", "X-Files season 5 DVD cover"),
 ("tt0751087", "Xfilesseason7.jpg", "X-Files season 7 DVD cover"),
 ("tt4549948", "The_X-Files_Season_10_DVD.png", "X-Files season 10 DVD cover"),
]
for ids, name, what in jobs:
    stage(ids.split(","), "en", name, what, "en.wikipedia season article infobox")
