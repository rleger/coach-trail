"""Génère races.js (profils, postes, traces). Lancer : python3 tools/races/gen.py"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join('..','..','races.js')
def load(f,scale):
    out=[]
    for p in open(f).read().strip().split(';'):
        a,b=p.split(','); out+= [round(float(a)*scale,2), int(round(float(b)))]
    return out
forts_prof=load('data/forts.txt',1)
wild_prof=load('data/wild.txt',0.001)

# s: supplies: water, drink, food, hot ; a: assistance (True/False/None) ; cut: cutoff "HH:MM" (+day offset)
FORTS = {
 "id":"forts", "name":"Trail des Forts", "sub":"L'intégrale 72 km", "short":"Forts",
 "phase":"RACE1", "prep":["CONS","SPE","AFF","RACE1"],
 "start":"2027-05-08T07:00", "place":"La Rodia, avenue de Chardonnet, Besançon",
 "km":71.5, "dp":2804, "dm":2804, "altMax":606, "altMin":231, "limit":"11h15 (Mazagran 18h15)",
 "poles":False, "night":None,
 "badges":["Dossard solidaire Vaincre la Mucoviscidose","1150 coureurs max","Bâtons interdits","Challenge National Trail FFA"],
 "src":[["Site officiel","https://www.traildesforts.com/races/72km-solo"],["Trace officielle (Trace de Trail)","https://tracedetrail.fr/fr/trace/361244"]],
 "drift":0.0,
 "scen":[{"k":"a","n":"Bonne journée","t":570},{"k":"b","n":"Cible","t":600,"def":True},{"k":"c","n":"Prudent","t":645}],
 "pts":[
  {"km":0,"n":"Besançon, La Rodia","alt":246,"s":[],"type":"start","ll":"47.23131,6.03874"},
  {"km":4.9,"n":"Bregille","alt":426,"s":["water"],"ll":"47.23485,6.04237","stop":0.5},
  {"km":19.3,"n":"Montfaucon","alt":597,"s":["drink","food"],"ll":"47.24133,6.08258","stop":2},
  {"km":26.6,"n":"Chemin de la Bro","alt":425,"s":["drink","food"],"ll":"47.22287,6.05201","stop":2},
  {"km":37.2,"n":"Fontain","alt":500,"s":["drink","food"],"a":False,"cut":"13:15","ll":"47.20561,6.03787","stop":2,"note":"Public et assistance interdits. Point relais et navette."},
  {"km":44.3,"n":"Pugey","alt":484,"s":["water"],"ll":"47.18427,5.98383","stop":0.5},
  {"km":50.6,"n":"Avanne","alt":234,"s":["drink","food"],"cut":"15:20","ll":"47.20103,5.96098","stop":2},
  {"km":58.0,"n":"Pont de Beure","alt":237,"s":["drink"],"cut":"16:35","ll":"47.21145,5.99675","stop":1},
  {"km":65.9,"n":"Chaudanne","alt":413,"s":["drink","food"],"ll":"47.22694,6.02351","stop":2},
  {"km":68.2,"n":"Passerelle Mazagran","alt":239,"s":[],"cut":"18:15","ll":"47.22714,6.03236"},
  {"km":68.9,"n":"Citadelle","alt":315,"s":[],"cut":"18:30","ll":"47.22703,6.03621","note":"Parking Trois-Châtels, passage dans la Citadelle."},
  {"km":71.5,"n":"Arrivée, La Rodia","alt":246,"s":["drink","food"],"type":"finish","ll":"47.23131,6.03874"}
 ],
 "forts":[14.4,17.73,19.91,27.29,29.12,40.32,56.14,61.31,65.88,69.39],
}
WILD = {
 "id":"wild", "name":"Wild 110", "sub":"Wildstrubel by UTMB", "short":"Wild",
 "phase":"RACE2", "prep":["MONT","SPE2","AFF2","RACE2"],
 "start":"2027-09-10T23:00", "place":"Place Ycoor, Crans-Montana (VS, Suisse)",
 "km":113.7, "dp":6597, "dm":6595, "altMax":2790, "altMin":1064, "limit":"30 h (dim. 05h00)",
 "poles":True, "night":{"rise":"07:00","set":"19:50"},
 "badges":["UTMB World Series 100M","8 Running Stones","Qualificative Western States","Inscrit le 17/11/2026"],
 "src":[["Page officielle","https://wildstrubel.utmb.world/fr/races/wild-110"],["Matériel obligatoire","https://wildstrubel.utmb.world/fr/mandatory-equipment"],["GPX officiel","https://pdf.utmb.world/raw/upload/v1793351881/wildstrubel/Races/Wild%20100M/GPX/WILD_110_K_officiel_fe0298a533.gpx"]],
 "drift":0.25,
 "scen":[{"k":"a","n":"Bonne journée","t":1320},{"k":"b","n":"Cible","t":1470,"def":True},{"k":"c","n":"Prudent","t":1620}],
 "pts":[]
}
raw = json.load(open('data/wild_points.json'))
for p in raw:
    sup = {"none":[],"drink":["drink"],"food":["drink","food"],"hotFood":["drink","food","hot"]}[p["supplies"] or "none"]
    if p["shortName"]=="Louwene": sup=["water"]
    q={"km":round(p["distance"]/1000,1),"n":p["name"].replace(" - Point d'eau (only water)","").replace(" (timing)",""),"alt":p["elevation"],"s":sup,
       "ll":"%.5f,%.5f"%(p["lat"],p["lon"]),"org":[p["fastest"],p["slowest"]]}
    if p["cutoff"]: q["cut"]=p["cutoff"]
    if p["hasBag"]: q["bag"]=True
    if p["hasRest"]: q["rest"]=True
    nm=p["shortName"]
    q["a"] = nm in ("Leukerbad","Kandersteg","Adelboden","Lenk","Crans-Montana")
    q["stop"] = {"Leukerbad":5,"Kandersteg":8,"Adelboden":20,"Lenk":8,"Cabane Wildstrubel":5,"Tseuzier":5}.get(nm, 2 if sup else 0)
    if not sup and nm not in ("Crans-Montana",): q["minor"]=True
    if p is raw[0]: q["type"]="start"; q["stop"]=0; q["n"]="Crans-Montana"; q.pop("org",None)
    if p is raw[-1]: q["type"]="finish"; q["stop"]=0; q["n"]="Arrivée, Crans-Montana"
    WILD["pts"].append(q)
for q in WILD["pts"]:
    if q["n"].startswith("Adelboden"): q["note"]="Base de vie : sac d'allègement (30 L), repas chaud, douches, repos."
    if q["n"].startswith("Kandersteg"): q["note"]="Assistance : 1 personne, patinoire (Kunsteisbahn)."
    if q["n"].startswith("Leukerbad"): q["note"]="Assistance : 1 personne, Sportarena."
    if q["n"].startswith("Lenk"): q["note"]="Assistance : 1 personne, école (Volksschule)."
    if q["n"].startswith("Pied Cabane"): q["note"]="Barrière : arrêté ici, on continue à pied jusqu'à Tseuzier."; q["n"]="Pied cabane, Rawil"
    if q["n"]=="Cabane Wildstrubel": q["note"]="Point culminant 2789 m."
    if q["n"].startswith("Varneralp"): pass
    if q["n"].startswith("Barrage"): q["note"]="Accès route par Ayent. Dernier ravito avant l'arrivée."
WILD["pts"][0]["a"]=False
for R,prof in ((FORTS,forts_prof),(WILD,wild_prof)): R["prof"]=prof
FORTS['trk']=json.load(open('trk/forts.json')); WILD['trk']=json.load(open('trk/wild.json'))
FORTS['tiles']='ign'; WILD['tiles']='swiss'
open(OUT,'w').write("/* Courses objectifs : profils, postes, infos assistance. Données officielles organisateurs, relevées le 11/12/2026. */\nwindow.RACES = "+json.dumps({"forts":FORTS,"wild":WILD},ensure_ascii=False,separators=(',',':'))+";\n")
print('ok', len(open(OUT).read()))

def gm(addr): 
    import urllib.parse; return "https://www.google.com/maps/search/?api=1&query="+urllib.parse.quote(addr)
FORTS["coach"]=[
 "Profil en dents de scie : la plus longue montée fait 450 m et la plus longue descente 230 m, mais les 2800 m D+ sont répartis en une vingtaine de bosses courtes, avec escaliers et passages techniques en ville. C'est un parcours de relances, pas de cols.",
 "Sans bâtons : power-hike mains sur les cuisses au-dessus de 15 %.",
 "Comparaison Renarde (10h28) : effort Minetti du même ordre, 80 km-équivalents ici contre 84 à la Renarde. La cible à 10h00 est cohérente ; 9h30 si le retest confirme un SV1 en hausse.",
 "Barrières sur 6,2 km/h : la marge est confortable dans les trois scénarios. Le risque ici est le départ trop rapide dans la foule (1150 coureurs, 4 vagues)."
]
FORTS["crew"]=[
 {"h":"Règles","li":[
   "<b>Fontain (km 37)</b> : ravitaillement interdit au public, assistance interdite.",
   "Suivre un coureur à vélo ou en roller est interdit.",
   "Les règles d'assistance sur les autres postes sortent avec le règlement et le programme 2027, quelques jours avant : à vérifier."]},
 {"h":"Où le voir","li":[
   "<b>Bregille (km 5)</b> : premier passage, tout près du départ.",
   "<b>Avanne (km 51) et Pont de Beure (km 58)</b> : le creux de la course, au bord du Doubs, accessibles en voiture.",
   "<b>Chaudanne (km 66), passerelle Mazagran (km 68) et Citadelle (km 69)</b> : trois passages dans la dernière heure, proches les uns des autres et du centre : on peut les enchaîner à pied puis filer à l'arrivée."]},
 {"h":"Sur place","li":[
   "Départ et arrivée à La Rodia, avenue de Chardonnet.",
   "Consigne sac (20 L max), pas de vestiaires, douches près de l'arrivée.",
   "Pas de repas d'arrivée : ravitaillement classique seulement. Parkings indiqués dans le programme à J-7 ; pas de parking camping-car."]}
]
FORTS["info"]=[
 {"h":"Avant","li":[
   "Retrait des dossards : vendredi 16h-20h, samedi 6h30-10h30.",
   "Justificatif : licence FFA ou PPS enregistré sur l'inscription.",
   "Vagues : 7h00 (sas élite et performance), 7h05, 7h10, 7h15.",
   "Index UTMB ou ITRA supérieur à 460 conseillé par l'organisation pour finir."]},
 {"h":"Matériel obligatoire (référence)","li":[
   "Hydratation 1 L minimum (1,5 L conseillé), réserve alimentaire, sifflet, couverture de survie.",
   "Veste de pluie si le plan météo est déclenché (annonce à J-2).",
   "Gobelet ou contenant personnel : aucun gobelet aux ravitos.",
   "Bâtons interdits."]},
 {"h":"Course solidaire","li":[
   "Dossard solidaire pré-réservé via la communauté TRAMUCO, au profit de Vaincre la Mucoviscidose.",
   "Lien de la page de collecte : à ajouter."]}
]
WILD["coach"]=[
 "Au moins une nuit complète (départ 23h) et une seconde nuit dès que l'on dépasse 21 h de course. Le point haut (cabane du Wildstrubel, 2789 m) arrive au km 92 : de nuit dans le scénario cible.",
 "Le Gemmi (km 23 à 27,6) est le premier vrai juge : environ +960 m à 20 % de moyenne, de nuit, avec 3 h de course dans les jambes. À monter sous SV1, quoi qu'il arrive autour.",
 "Les temps de passage tiennent compte d'une dérive de fatigue (+25 % d'allure ajustée entre le départ et l'arrivée). Ils seront recalés après les Forts, sur le chrono réel et le retest labo.",
 "Repères UTMB : les heures « 1er » et « dernier » de l'organisation encadrent la course. Le dernier passe à quelques minutes des barrières : viser au moins 1 h de marge partout."
]
WILD["crew"]=[
 {"h":"Règles","li":[
   "Aucune navette organisateur pour les accompagnateurs : voiture ou transports publics suisses (<a href=\"https://www.sbb.ch/fr\" target=\"_blank\" rel=\"noopener\">CFF/SBB</a>).",
   "Assistance autorisée seulement à <b>Leukerbad, Kandersteg, Adelboden et Lenk</b>, <b>une seule personne</b> par coureur dans la zone officielle.",
   "Ailleurs on peut encourager, mais aucune assistance."]},
 {"h":"Adresses d'assistance","li":[
   "<b>Leukerbad</b> : <a href=\""+gm("Sportarena, Römerweg 2, 3954 Leukerbad")+"\" target=\"_blank\" rel=\"noopener\">Sportarena, Römerweg 2</a>",
   "<b>Kandersteg</b> : <a href=\""+gm("Kunsteisbahn, Eisbahnweg, 3718 Kandersteg")+"\" target=\"_blank\" rel=\"noopener\">patinoire, Eisbahnweg</a>",
   "<b>Adelboden</b> : <a href=\""+gm("Zelgstrasse 3, 3715 Adelboden")+"\" target=\"_blank\" rel=\"noopener\">Zelgstrasse 3</a> (base de vie, sac d'allègement)",
   "<b>Lenk</b> : <a href=\""+gm("Volksschule, Schulhausstrasse, 3775 Lenk")+"\" target=\"_blank\" rel=\"noopener\">école, Schulhausstrasse</a>"]},
 {"h":"Pièges de la route","li":[
   "<b>Train-auto du Lötschberg</b> (Goppenstein vers Kandersteg) fermé la nuit : dernier départ 23h06, premier 5h15 (arrivée 5h31). Sinon par Berne, Spiez et Frutigen : environ 3 h.",
   "<b>Adelboden vers Lenk</b> : la route du Hahnenmoos est interdite, passer par Frutigen et Spiez, environ 1h30.",
   "Gemmi : pas d'accès la nuit (téléphérique fermé). Varneralp et Ueschine : à pied seulement.",
   "Pour voir sans assister : Sillerebüel, Iffigenalp, cabane du Wildstrubel, barrage de Tseuzier (route par Ayent)."]},
 {"h":"Abandon","li":[
   "Bus organisateur vers Crans-Montana depuis Leukerbad, Kandersteg, Adelboden, Iffigenalp, Lenk et Tseuzier.",
   "Arrêté au pied de la cabane du Wildstrubel : on continue à pied jusqu'à Tseuzier."]}
]
WILD["info"]=[
 {"h":"Avant","li":[
   "Retrait des dossards : vendredi 10 septembre, 11h-22h, place Ycoor. En personne, pièce d'identité et QR code.",
   "Sac de 30 L remis au retrait : déposé au départ, récupéré à Adelboden puis à l'arrivée.",
   "Vagues selon l'UTMB Index : 23h00, 23h10, 23h20, 23h30. Partir avant sa vague : 2 h de pénalité.",
   "Assurance accident valable en Suisse couvrant recherche et sauvetage obligatoire. Pas de certificat médical.",
   "Suivi en direct et sécurité : application LiveTrail installée et active, téléphone jamais en mode avion."]},
 {"h":"Zone protégée de Leukerbad","li":[
   "District franc fédéral : rester strictement sur le tracé, y compris à l'entraînement.",
   "Frontale au minimum utile, faisceau vers le sol."]},
 {"h":"Matériel obligatoire (référence)","li":[
   "Sac, téléphone allumé avec LiveTrail, gobelet 15 cl, 1 L d'eau, 2 frontales avec piles de rechange, couverture de survie, sifflet, bande adhésive 100 × 6 cm, réserve alimentaire, collant long, veste imperméable à capuche (coutures soudées), seconde couche chaude, pièce d'identité.",
   "Kits temps chaud ou temps froid : l'organisation décide lequel avant le retrait des dossards."]},
 {"h":"Après","li":[
   "Place Ycoor : douches, salle de repos, massages, repas d'après-course, sacs coureurs.",
   "Finisher : éligible au tirage au sort de la Western States 100."]}
]
WILD['color']='#ec4899'
FD={"Bregille":(220,40),"Montfaucon":(713,363),"Chemin de la Bro":(817,638),"Fontain":(1204,950),"Pugey":(1531,1293),"Avanne":(1658,1670),"Pont de Beure":(2105,2111),"Chaudanne":(2641,2474),"Passerelle Mazagran":(2657,2666),"Citadelle":(2735,2668),"Arrivée, La Rodia":(2804,2804)}
for q in FORTS["pts"]:
    q["dp"],q["dm"]=FD.get(q["n"],(0,0))
WD=[(0,0),(942,209),(998,1117),(1985,1146),(2047,2374),(2606,2376),(3258,2378),(3258,2654),(3258,3064),(3381,3549),(3845,3610),(4338,3862),(4446,3993),(4450,4882),(5008,4922),(5991,4942),(6232,4942),(6289,5360),(6320,6041),(6597,6595)]
for q,(a,b) in zip(WILD["pts"],WD): q["dp"],q["dm"]=a,b
FORTS["badges"]=[b for b in FORTS["badges"]]
WILD["badges"]=[b for b in WILD["badges"] if not b.startswith("Inscrit")]
for R in (FORTS,WILD): R["info"]=[b for b in R["info"] if not b["h"].startswith("Matériel")]
FORTS["gear"]=[
 {"h":"Obligatoire","li":[
  "Système d'hydratation rempli : 1 L minimum (1,5 L conseillé)",
  "Réserve alimentaire",
  "Sifflet",
  "Couverture de survie",
  "Gobelet ou contenant personnel (aucun gobelet aux ravitos)"]},
 {"h":"Selon la météo","li":["Vêtement de pluie si le plan météo est déclenché (annonce à J-2)"]},
 {"h":"Interdit","li":["Bâtons"],"no":True},
 {"h":"Papiers","li":["Licence FFA ou PPS enregistré","Carte de retrait du dossard (mail quelques jours avant)","Pièce d'identité"]}
]
WILD["gear"]=[
 {"h":"Kit de base","li":[
  "Sac (ou portage permettant d'y fixer la puce de chronométrage)",
  "Smartphone allumé en permanence, réseau suisse, LiveTrail installé et activé (mode avion interdit) ; batterie de secours fortement conseillée",
  "Gobelet personnel 15 cl minimum (bidon ou flasque à bouchon refusés)",
  "Réserve d'eau 1 L minimum",
  "2 lampes en état de marche, avec piles ou batteries de rechange pour chacune (200 lumens ou plus conseillés pour la principale)",
  "Couverture de survie 1,40 × 2 m minimum",
  "Sifflet",
  "Bande élastique adhésive 100 × 6 cm minimum",
  "Réserve alimentaire (conseil : 800 kcal, soit 2 gels et 2 barres de 65 g)",
  "Pantalon ou collant long, ou collant et chaussettes couvrant entièrement les jambes",
  "Veste imperméable et respirante avec capuche d'origine, coutures soudées (conseil : 10 000 Schmerber, RET inférieur à 13)",
  "Seconde couche chaude manches longues 180 g minimum (homme, taille M), ou sous-vêtement chaud 110 g minimum et coupe-vent déperlant",
  "Pièce d'identité"]},
 {"h":"Kit temps chaud (si l'organisation le déclenche)","li":[
  "Lunettes de soleil",
  "Casquette saharienne ou équivalent couvrant tête et nuque",
  "Crème solaire (FPS 50 conseillé)",
  "Réserve d'eau 2 L minimum"]},
 {"h":"Kit temps froid (si l'organisation le déclenche)","li":[
  "Troisième couche chaude (type doudoune)",
  "Lunettes de protection (une paire photochromique peut servir aux deux kits)",
  "Bonnet",
  "Gants chauds et imperméables",
  "Surpantalon imperméable (en plus du collant du kit de base)",
  "Chaussures de trail robustes et fermées (minimalistes ou ultralégères refusées)"]},
 {"h":"Conseillé par l'organisation","li":[
  "Bâtons (terrain gras, pluie, neige)",
  "Bol et couverts réutilisables (aucun ustensile aux postes)",
  "Vêtements chauds de rechange",
  "Anti-frottement",
  "Billet de 20 CHF",
  "Couteau ou ciseaux pour la bande adhésive",
  "Nécessaire de couture"],"opt":True}
]
WILD["gearNote"]="Tout le matériel est porté pendant toute la course, contrôlable à tout moment. Le kit chaud ou froid est annoncé avant le retrait des dossards."
FORTS["gearNote"]="Matériel à présenter sur demande avant le départ, pendant la course et à l'arrivée."
# trajets de l'équipe d'assistance : t en minutes, approximations à vérifier
WILD["legs"]=[
 {"from":"Crans-Montana","to":"Leukerbad","opts":[{"m":"🚗","t":50,"d":"par Sierre et Leuk"}]},
 {"from":"Leukerbad","to":"Kandersteg","opts":[
   {"m":"🚗🚆","t":66,"d":"train-auto du Lötschberg à Goppenstein","via":"Autoverlad Goppenstein","train":{"drive":45,"first":"05:15","last":"23:06","ride":16,"after":5}},
   {"m":"🚗","t":180,"d":"par Berne, Spiez et Frutigen","via":"Bern|Spiez"}]},
 {"from":"Kandersteg","to":"Adelboden","opts":[{"m":"🚗","t":45,"d":"par Frutigen"}]},
 {"from":"Adelboden","to":"Lenk","opts":[{"m":"🚗","t":90,"d":"par Frutigen et Spiez (Hahnenmoos fermé)","via":"Spiez"}]},
 {"from":"Lenk","to":"Barrage de Tseuzier","opts":[
   {"m":"🚗🚆","t":180,"d":"par Spiez, train-auto du Lötschberg, Sion et Ayent","via":"Autoverlad Kandersteg|Sion","train":{"drive":85,"first":"05:15","last":"23:06","ride":16,"after":80}},
   {"m":"🚗","t":195,"d":"par le col du Pillon, Aigle et Sion","via":"Col du Pillon|Aigle"}]},
 {"from":"Barrage de Tseuzier","to":"Arrivée, Crans-Montana","opts":[{"m":"🚗","t":35,"d":"par Ayent"}]}
]
FORTS["legs"]=[
 {"from":"Besançon, La Rodia","to":"Bregille","opts":[{"m":"🚶","t":25,"d":"montée à pied depuis La Rodia"}]},
 {"from":"Bregille","to":"Montfaucon","opts":[{"m":"🚗","t":20,"d":"par Morre ou Chalezeule"}]},
 {"from":"Montfaucon","to":"Avanne","opts":[{"m":"🚗","t":30,"d":"par la rocade"}]},
 {"from":"Avanne","to":"Pont de Beure","opts":[{"m":"🚗","t":10,"d":"le long du Doubs"}]},
 {"from":"Pont de Beure","to":"Chaudanne","opts":[{"m":"🚗","t":15,"d":"par Velotte"}]},
 {"from":"Chaudanne","to":"Citadelle","opts":[{"m":"🚶","t":25,"d":"à pied par le centre"},{"m":"🚗","t":12,"d":"parking Trois-Châtels"}]},
 {"from":"Citadelle","to":"Arrivée, La Rodia","opts":[{"m":"🚶","t":20,"d":"à pied, descente vers le Doubs"}]}
]
FORTS["legNote"]="Temps de trajet estimés, à vérifier sur place : routes fermées et parkings sont annoncés dans le programme à J-7."
WILD["legNote"]="Temps de trajet estimés, à vérifier sur CFF/SBB et Google Maps. Le train-auto Goppenstein vers Kandersteg ne circule pas la nuit (dernier 23h06, premier 5h15)."
WILD["crewPlan"]=["Leukerbad","Kandersteg","Adelboden","Lenk","Barrage de Tseuzier","Arrivée, Crans-Montana"]
FORTS["crewPlan"]=["Bregille","Avanne","Pont de Beure","Chaudanne","Citadelle","Arrivée, La Rodia"]
open(OUT,'w').write("/* Courses objectifs : profils, postes, infos assistance. Données officielles des organisateurs, relevées le 11/12/2026. */\nwindow.RACES = "+json.dumps({"forts":FORTS,"wild":WILD},ensure_ascii=False,separators=(',',':'))+";\n")
print('ok2', len(open(OUT).read()))
