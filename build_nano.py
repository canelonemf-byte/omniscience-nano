import json,csv,hashlib,os,shutil,datetime,unicodedata,re
from pathlib import Path
# Datos OMNISCIENCE: relativa al repo o variable OMNISCIENCE_DATA
S = os.environ.get("OMNISCIENCE_DATA", str(Path(__file__).resolve().parent / "data" / "omniscience"))
N = os.path.join(S, "nano")
os.makedirs(N, exist_ok=True)
os.makedirs(S, exist_ok=True)
A="Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de inteligencia artificial"
AL="Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de IA"
D=lambda *x:[ "https://doi.org/"+i for i in x]
H=[
("NANO-01","Entropía vibracional de nanopartículas","La entropía vibracional por átomo de nanopartículas de Cu, Ag, Au y MgO calculada con MatterSim/phonopy (modos de superficie blandos) excede la del sólido masivo con un exceso ΔS(298 K) que escala linealmente con la fracción de átomos de superficie (R² ≥ 0.9) para diámetros 1.5–4 nm","R² < 0.9 en el ajuste ΔS frente a fracción superficial, o ΔS(298) < 0 en algún tamaño ≥ 2 nm","MatterSim (UM-19, E3 en sólidos masivos) + phonopy en clústeres aislados (caja de vacío ≥ 12 Å, sin q), 4 tamaños por material; control MACE-MP-0; control DFT GPAW de un clúster Cu55",D("10.1016/j.pmatsci.2009.05.002","10.1016/j.scriptamat.2015.07.021","10.48550/arXiv.2405.04967"),"Parcialmente publicado: el exceso de entropía vibracional en nanocristales se conoce (revisión de Fultz). No hallado: prueba prerregistrada con potenciales universales frente a una ley de escala fijada de antemano","E1"),
("NANO-02","Cruce de tamaño anatasa/rutilo","Con E_bulk(A−R) tomado del experimento (+9 meV/át, UM-18/UM-22 muestran que MatterSim y DFT invierten el signo) y energías de superficie de MatterSim, el diámetro de cruce anatasa→rutilo predicho cae en 5–40 nm","Diámetro de cruce fuera de 5–40 nm o energía superficial anatasa(101) MatterSim fuera de ±30 % de la referencia DFT publicada",
"MatterSim y MACE: losas TiO2 rutilo (110),(100),(101) y anatasa (101),(001),(100), 6–10 capas; construcción de Wulff propia; modelo termodinámico ΔG(d)=ΔH_bulk+ (6/d)Δγ·V_m; control GPAW PBE de anatasa(101)",D("10.1073/pnas.251534898","10.1039/a802619j","10.1103/PhysRevB.70.235403","10.1103/PhysRevB.63.155409"),"Mayormente publicado (Zhang–Banfield 1998; Barnard 2004 con DFT). Nuevo solo: separar error bulk (conocido en este proyecto) de error de superficie con potenciales universales, prerregistrado","E1"),
("NANO-03","Energías de superficie con potenciales universales","MatterSim subestima las energías superficiales de elementos metálicos (Cu, Ag, Au, Al, Ni, Pt, Pd, W, Mo, Fe) de forma sistemática; una corrección lineal única γ_corr=a·γ_ML ajustada en 5 elementos reduce el MAE fuera de muestra por debajo de 0.10 J/m²","MAE fuera de muestra con corrección ≥ 0.10 J/m² o pendiente a fuera de 1.05–1.5",
"MatterSim/MACE: losas (111),(100),(110) relajadas; referencia DFT del conjunto de Tran et al.; partición 5/5 fijada por orden alfabético antes de calcular",D("10.1038/sdata.2016.80","10.1038/s41524-024-01500-6","10.1021/acsami.4c03815"),"El ablandamiento sistemático ya está publicado (Deng et al., Focassio et al.). Nuevo: corrección de un parámetro prerregistrada y evaluada fuera de muestra para MatterSim","E1"),
("NANO-04","Fonones de materiales 2D","Las frecuencias ZA/TA/LA y de modos ópticos en Γ de grafeno, h-BN y MoS2 monocapa con MatterSim quedan dentro de ±5 % de referencias DFT/experimentales publicadas, y la dispersión ZA es cuadrática (ω∝q², exponente 1.8–2.2) cerca de Γ tras aplicar la regla de suma rotacional","Más de 2 de 9 frecuencias fuera de ±5 % o exponente ZA fuera de 1.8–2.2",
"MatterSim + phonopy, supercelda 6×6×1, vacío 20 Å; control MACE-MP-0; control GPAW PBE para grafeno en Γ",D("10.1103/PhysRevB.71.205214","10.1103/PhysRevB.84.155413","10.1038/s41524-025-01650-1"),"Benchmarks de fonones con potenciales universales existen para sólidos masivos; no hallé uno prerregistrado centrado en el modo ZA de monocapas. Originalidad parcial","E1"),
("NANO-05","Entropía de monocapas frente a masivo","La entropía vibracional S(298) por átomo de MoS2, h-BN y grafeno monocapa excede la del masivo en 0.05–0.6 k_B/át, y D3 (UM-20) en el masivo cambia esa diferencia menos de 0.1 k_B/át","ΔS(mono−masivo) fuera de 0.05–0.6 k_B/át en alguno, o efecto D3 ≥ 0.1 k_B/át",
"MatterSim(+D3 para masivo) + phonopy; mismas mallas de q; réplica con semilla y malla distintas",D("10.1103/PhysRevB.71.205214","10.1103/PhysRevB.84.155413","10.1063/1.3382344"),"Cálculos individuales existen en la literatura; la prueba comparativa con D3 es propia. Originalidad parcial","E0"),
("NANO-06","Energía de exfoliación de haluros en capas","MatterSim+D3 (UM-20 corrige volúmenes de MgCl2, CaI2, MgBr2 a <1.1 %) reproduce energías de exfoliación de compuestos en capas dentro de ±25 % frente a la referencia vdW-DF/RPA publicada","Más de 1 de 6 compuestos (grafito, h-BN, MoS2, MgCl2, CaI2, MgBr2) fuera de ±25 %",
"MatterSim+D3(BJ): E_exf = (E_mono − E_bulk/n)/A; compara con cálculos de alta jerarquía publicados",D("10.1103/PhysRevLett.108.235502","10.1038/s41565-017-0035-5","10.1063/1.3382344"),"Energías de exfoliación DFT publicadas a gran escala (Mounet 2018, Björkman 2012). Nuevo: test con potencial universal+D3 heredado de UM-20","E1"),
("NANO-07","Conductividad térmica de nanohilos de Si","La conductividad térmica de nanohilos de Si de 2–5 nm calculada con MatterSim (dinámica molecular de no equilibrio) disminuye con el diámetro y, extrapolada, queda dentro de un factor 2 de medidas en nanohilos de 22–115 nm","Tendencia no monótona o desacuerdo > factor 2 con la medida",
"MatterSim NEMD (ASE), longitudes 10–40 nm; control de convergencia en longitud; coste alto",D("10.1063/1.1616981"),"Ampliamente estudiado con potenciales clásicos. Bajo grado de novedad; solo como test de transferencia","E0"),
("NANO-08","Conductividad térmica de grafeno con potencial universal","κ de grafeno monocapa calculado con MatterSim (BTE con fuerzas de tercer orden) queda en el rango experimental 2000–5300 W/m·K","κ(300 K) fuera de 2000–5300 W/m·K",
"MatterSim + phono3py (no instalado: requiere instalación) supercelda 5×5×1; control MACE",D("10.1021/nl0731872","10.1016/j.scriptamat.2015.07.021"),"κ de grafeno con potenciales ML ya se ha estudiado; benchmark Matbench incluye κ de sólidos. Originalidad baja","E0"),
("NANO-09","Estabilidad dinámica de superficies","Las losas de TiO2 rutilo(110) y anatasa(101) relajadas con MatterSim no muestran modos imaginarios <−0.3 THz en Γ, al contrario que el rutilo masivo fuera de volumen experimental (UM-16)","Algún modo < −0.3 THz en Γ en las losas relajadas",
"MatterSim + phonopy en Γ de losas 6 capas; control MACE; control GPAW Γ-only en anatasa(101) 4 capas",D("10.1103/PhysRevB.63.155409","10.1016/j.scriptamat.2015.07.021"),"No hallé prueba prerregistrada con potenciales universales; conexión con UM-16 propia","E0"),
("NANO-10","Entalpía de superficie de nanopolvos por calorimetría","La diferencia de entalpía superficial anatasa−rutilo derivada de MatterSim (γ con Wulff) reproduce el signo y está dentro de ±50 % de la diferencia calorimétrica publicada (rutilo 2.2, anatasa 0.4 J/m²)","Signo erróneo o fuera de ±50 %",
"Mismas losas que NANO-02; reutiliza su cálculo (coste marginal cero)",D("10.1073/pnas.251534898","10.1021/acsami.4c03815"),"Comparaciones DFT–calorimetría publicadas; con potencial universal prerregistrado no hallado","E1"),
]
ts=datetime.datetime.now().strftime("%Y%m%d_%H%M")
fecha=datetime.datetime.now().strftime("%Y-%m-%d %H:%M Europe/Madrid")
hip=[{"id":i,"tema":t,"afirmacion":a,"criterio_falsacion":c,"simulacion_propuesta":s,"referencias_doi":r,"doi_verificados_crossref":True,"originalidad":o,"nivel_E":e} for i,t,a,c,s,r,o,e in H]
rec={"campana":"C-NANO-001","base":["NANO-03","NANO-02","NANO-10"],"alcance":"10 metales × 3 facetas (NANO-03) + 6 losas TiO2 (NANO-02/10) con MatterSim y MACE, 1 control GPAW anatasa(101)","coste_estimado":"MatterSim/MACE: ~2–4 h CPU; control GPAW: ~6–10 h en segundo plano","razon":"reutiliza pipeline y datos de UM-18/UM-22; criterios numéricos con referencias DFT/calorimétricas; E2 alcanzable con prerregistro, E3 con réplica y control"}
cart={"meta":{"proyecto":"omniscience","modulo":"nano","fecha":fecha,"autoria":A,"orcid":"0000-0001-8601-1963","licencia":"CC BY 4.0","nota":"contenido original; fuentes citadas solo por DOI"},
"objetivo":"Especialización en nanotecnología: llevar resultados Universal Matter/Phonon (UM-16..UM-22) a escala nano con hipótesis falsables",
"datos_clave":{"n_hipotesis":len(hip),"niveles":{"E0":sum(h["nivel_E"]=="E0" for h in hip),"E1":sum(h["nivel_E"]=="E1" for h in hip)},"hipotesis":hip},
"tareas":["prerregistrar C-NANO-001","congelar código antes de calcular","instalar phono3py solo si se aprueba NANO-08"],
"riesgos":["ablandamiento sistemático de potenciales universales en superficies","orden bulk TiO2 invertido (UM-22): NANO-02 usa ΔH_bulk experimental","ninguna hipótesis es totalmente nueva"],
"decisiones":["nivel máximo E1: no se ha ejecutado ningún cálculo","sin escritura en repositorios, sin entrenar ni publicar"],
"proximo_paso":rec}
json.dump(cart,open(N+"/cartera_nano.json","w"),ensure_ascii=False,indent=1)
md=["# Cartera nano OMNISCIENCE","",f"Autoría: {A} · ORCID 0000-0001-8601-1963 · {fecha}","","## objetivo",cart["objetivo"],"","## datos_clave"]
for h in hip: md+= [f"### {h['id']} · {h['tema']} ({h['nivel_E']})",f"- afirmacion: {h['afirmacion']}",f"- criterio_falsacion: {h['criterio_falsacion']}",f"- simulacion: {h['simulacion_propuesta']}",f"- doi: {' ; '.join(h['referencias_doi'])}",f"- originalidad: {h['originalidad']}",""]
md+=["## tareas"]+["- "+x for x in cart["tareas"]]+["","## riesgos"]+["- "+x for x in cart["riesgos"]]+["","## decisiones"]+["- "+x for x in cart["decisiones"]]+["","## proximo_paso",json.dumps(rec,ensure_ascii=False)]
open(N+"/cartera_nano.md","w").write("\n".join(md)+"\n")
# register
reg = S+"/evidence_register.csv"
if os.path.isfile(reg):
  shutil.copyfile(reg, S+f"/evidence_register.bak_nano_{ts}.csv")
  ids={r[0] for r in csv.reader(open(reg, encoding="utf-8"))}
  with open(reg,"a",newline="",encoding="utf-8") as f:
    w=csv.writer(f)
    for h in hip:
      if h["id"] in ids: continue
      w.writerow([h["id"],"Nano (UM/Phonon)",h["afirmacion"],"nano/cartera_nano.json",h["nivel_E"],"Hipótesis sin cálculo; criterio: "+h["criterio_falsacion"],h["simulacion_propuesta"]," ; ".join(h["referencias_doi"])+". Originalidad: "+h["originalidad"]])
logp = S+"/log_avances.md"
if os.path.isfile(logp):
  shutil.copyfile(logp, S+f"/log_avances.bak_nano_{ts}.md")
  open(logp,"a",encoding="utf-8").write(f"\n## {fecha} · Especialización nano (NANO-01..NANO-{len(hip):02d})\n- Cartera en nano/cartera_nano.json/.md; {len(hip)} hipótesis (E0/E1, sin cálculos). DOIs verificados en Crossref/doi.org.\n- Pares LoRA en nano/lora_pares_nano_fusion.jsonl.\n- **Próximo paso:** prerregistrar C-NANO-001 (NANO-03 + NANO-02/10).\n- Autoría: {AL} · ORCID 0000-0001-8601-1963\n")
# lora
def llp(meta,obj,dk,ta=[],ri=[],de=[],pp=""): return json.dumps({"meta":meta,"objetivo":obj,"datos_clave":dk,"tareas":ta,"riesgos":ri,"decisiones":de,"proximo_paso":pp},ensure_ascii=False,separators=(",",":"))
pairs=[]
def add(ins,resp,orig,ne):
  src=S+"/nano/cartera_nano.json"
  norm=re.sub(r"\s+"," ",unicodedata.normalize("NFKC",(ins+resp).lower())).strip()
  pid=hashlib.sha256((("knowledge/omniscience/nano/cartera_nano.json")+hashlib.sha256(norm.encode()).hexdigest()).encode()).hexdigest()[:16]
  pairs.append({"instruction":ins,"response":resp,"autor":AL,"fuente":src,"fuente_repo":"knowledge/omniscience/nano/cartera_nano.json","licencia":"CC BY 4.0","proyecto":"omniscience","simulado":False,"nivel_E":ne,"origen":orig,"id":pid})
for h in hip:
  m={"origen":h["id"],"nivel_E":h["nivel_E"],"tipo":"hipotesis_nano"}
  add(f"¿Qué afirma la hipótesis {h['id']} ({h['tema']}) de OMNISCIENCE y qué nivel de evidencia tiene?",llp(m,h["tema"],[h["afirmacion"],"Nivel: "+h["nivel_E"]],de=["sin cálculos ejecutados"]),h["id"],h["nivel_E"])
  add(f"¿Cómo se falsaría {h['id']} y con qué simulación verificable?",llp(m,"criterio de falsación",[h["criterio_falsacion"]],ta=[h["simulacion_propuesta"]],pp="prerregistrar antes de calcular"),h["id"],h["nivel_E"])
  add(f"¿Es original {h['id']} y qué referencias la respaldan?",llp(m,"originalidad",[h["originalidad"]]+h["referencias_doi"],ri=["citar solo por DOI"]),h["id"],h["nivel_E"])
add("¿Qué campaña nano conviene prerregistrar primero en OMNISCIENCE?",llp({"origen":"C-NANO-001","nivel_E":"E1","tipo":"recomendacion"},"siguiente campaña",[rec["alcance"],rec["coste_estimado"]],de=[rec["razon"]],pp="prerregistrar C-NANO-001"),"C-NANO-001","E1")
with open(N+"/lora_pares_nano_fusion.jsonl","w") as f:
  for p in pairs: f.write(json.dumps(p,ensure_ascii=False)+"\n")
print(len(hip),len(pairs),ts)
