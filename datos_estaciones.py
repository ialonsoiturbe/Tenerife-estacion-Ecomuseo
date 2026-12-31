#Al ser tan grande el archivo de datos, se decidió separar los datos de cada estación en un archivo diferente.
import pandas as pd
from pathlib import Path

#Rutas de cada estación meteorológica en Tenerife.
estaciones = {
    "ecomuseo": "https://datos.tenerife.es/ckan/dataset/f9564dce-9106-4747-9758-51bed4f12afa/resource/99a5dd1d-b72b-4e1c-a1da-6698fb4b8dcc/download/datos-meteorologicos-diarios-ecomuseo-2026.csv",
    "tenoalto": "https://datos.tenerife.es/ckan/dataset/c39a5ac7-534a-411f-bb0b-b6415d58237f/resource/f885353d-3bb3-42ba-b527-5cb190ef837a/download/datos-meteorologicos-diarios-teno_alto-2026.csv",
    "correderas": "https://datos.tenerife.es/ckan/dataset/1e0029f3-ebb0-4f1f-9fbc-737676ddf9f8/resource/1945416d-0eba-4086-b32c-389f8780b9ad/download/datos-meteorologicos-diarios-montana_correderas-2026.csv",
    "sietefuentes": "https://datos.tenerife.es/ckan/dataset/597a776d-c4fa-45f3-b604-d6da7b5bdc6d/resource/ef91f479-ed18-41aa-94df-258a5ce72743/download/datos-meteorologicos-diarios-siete_fuentes-2026.csv",
    "llanadas": "https://datos.tenerife.es/ckan/dataset/d44cc9fe-af7e-41ac-9f4d-41dd3c83c18f/resource/c9474661-5a95-4e04-a15e-211ede796791/download/datos-meteorologicos-diarios-llanadas-2026.csv",
    "vilaflorforestal": "https://datos.tenerife.es/ckan/dataset/21298cab-f6aa-4f80-812a-e369360fdbde/resource/a8e1a27e-53e3-41fc-b000-b3c7fa5499e5/download/datos-meteorologicos-diarios-vilaflor_forestal-2026.csv",
    "tacorth": "https://datos.tenerife.es/ckan/dataset/591389fd-c66b-4dcb-9f38-e9186508e994/resource/3ce41893-a411-4e82-ab98-dc84b363065c/download/datos-meteorologicos-diarios-tacorth-2026.csv",
    "araya": "https://datos.tenerife.es/ckan/dataset/db1eee35-d3b5-474d-b095-d65dfb476c79/resource/a05a33c0-93ef-4f4d-9122-f4bc9300612a/download/datos-meteorologicos-diarios-araya-2026.csv",
    "llanitop": "https://datos.tenerife.es/ckan/dataset/5a1d90e0-cc1c-49aa-8a97-bcb1e6996216/resource/db289885-1b25-43c7-afe9-9ef410cbc240/download/datos-meteorologicos-diarios-llanitop-2026.csv",
    "mazape": "https://datos.tenerife.es/ckan/dataset/2fa0b8f5-aabf-499f-b7a5-8be2a7e0ad88/resource/58a98d3d-e5a8-4720-a79a-1029459ce73b/download/datos-meteorologicos-diarios-imetos_mazape-2026.csv",
    "ravelo": "https://datos.tenerife.es/ckan/dataset/7063b00e-7003-4eb6-948b-1f2a721e870e/resource/9b2c7a1e-ec2e-425b-a930-9646ee3628bb/download/datos-meteorologicos-diarios-imetos_ravelo-2026.csv",
    "tacoronte": "https://datos.tenerife.es/ckan/dataset/c289f321-bee6-4a40-b909-1945653b8eaf/resource/f1563ff1-27f5-446b-a528-090632e8b5c9/download/datos-meteorologicos-diarios-imetos_tacoronte-2026.csv",
    "benijth": "https://datos.tenerife.es/ckan/dataset/302d8125-13d1-4229-9589-f7fb9c171a6f/resource/ef0e3d40-ce98-4439-aa8d-d8408101a1b0/download/datos-meteorologicos-diarios-benijth-2026.csv",
    "toponegr": "https://datos.tenerife.es/ckan/dataset/a9d03de1-9bef-45e6-9a44-87c7c5448c80/resource/2bb93d32-590e-4ec6-ac63-8a1776ac50ba/download/datos-meteorologicos-diarios-toponegr-2026.csv",
    "trigoth": "https://datos.tenerife.es/ckan/dataset/7ae627c4-30ef-4ebd-8e45-f9b9db2e9c69/resource/827a3917-06b3-46c8-904a-703fa30fe3af/download/datos-meteorologicos-diarios-trigoth-2026.csv",
    "drago": "https://datos.tenerife.es/ckan/dataset/facd9201-6c75-45ed-bbb7-9f331462af3a/resource/1721c4bb-a5e5-44a1-b9f2-334480814a6d/download/datos-meteorologicos-diarios-drago-2026.csv",
    "igueste": "https://datos.tenerife.es/ckan/dataset/4dbcf63a-519e-481f-b885-b74bc87ed217/resource/f64c5c76-6a8f-4d4f-a7fa-6f9dcc355d24/download/datos-meteorologicos-diarios-igueste-2026.csv",
    "pozoth": "https://datos.tenerife.es/ckan/dataset/8e666130-b7a6-482d-8454-7bdbb1541fb8/resource/c0202325-5e2e-4b8d-afa6-c79d1453953d/download/datos-meteorologicos-diarios-pozoth-2026.csv",
    "guiath": "https://datos.tenerife.es/ckan/dataset/aace4d39-e4f9-4f9e-b1f6-69c4c6267486/resource/09665668-7b05-494b-b795-bf713dcd2d13/download/datos-meteorologicos-diarios-guiath-2026.csv",
    "eres": "https://datos.tenerife.es/ckan/dataset/1d4a033d-9c05-47bc-bbee-89fd550e4340/resource/3c98d0aa-9f54-4ea9-b83e-74665bacb8ee/download/datos-meteorologicos-diarios-eres-2026.csv",
    "elviento": "https://datos.tenerife.es/ckan/dataset/4fb98ac2-7a23-4fd6-b90e-d149a6cb6332/resource/5b93b0c1-5e0b-4b81-a054-05739d41ea4d/download/datos-meteorologicos-diarios-elviento-2026.csv",
    "redonth": "https://datos.tenerife.es/ckan/dataset/2759e773-21b8-4904-bcd0-6f78537e898c/resource/513ef261-7672-487b-ade6-92f7c408ba34/download/datos-meteorologicos-diarios-redonth-2026.csv",
    "abonacop": "https://datos.tenerife.es/ckan/dataset/446511a6-057b-40c1-a917-79ea18460736/resource/fc3539db-61b7-44c5-954d-5619c9ad3a3d/download/datos-meteorologicos-diarios-abonacop-2026.csv",
    "chioth": "https://datos.tenerife.es/ckan/dataset/3cc24665-6749-405d-bfd4-798b03d0b441/resource/cf5e5086-f4b6-42e9-b95e-0ee797537b85/download/datos-meteorologicos-diarios-chioth-2026.csv",
    "pabloth": "https://datos.tenerife.es/ckan/dataset/3ff30ef4-7d1d-4056-8dc6-05cab8bc657d/resource/1946ac6b-d058-4b28-917d-7d50195a9bc7/download/datos-meteorologicos-diarios-palobth-2026.csv",
    "elrosario": "https://datos.tenerife.es/ckan/dataset/2138090b-3aa2-4c98-b60b-2c8923fa0d36/resource/523b2077-aa39-4ea6-9576-b844e65887e7/download/datos-meteorologicos-diarios-elrosario-2026.csv",
    "suerteth": "https://datos.tenerife.es/ckan/dataset/e6b81c5f-fcff-4f47-a41d-91aa167c9dde/resource/2bc2e7ba-9473-4c51-a2a6-72e9f7d2c91b/download/datos-meteorologicos-diarios-suerteth-2026.csv",
    "silos": "https://datos.tenerife.es/ckan/dataset/cf822c18-8b90-4de5-8433-df1a0ed2b92e/resource/1b49937e-1162-4f8b-bc1e-f46000872fb0/download/datos-meteorologicos-diarios-silos-2026.csv",
    "ursumedi": "https://datos.tenerife.es/ckan/dataset/cd97cf45-7eed-4383-8b6f-d8ffa0d17686/resource/325a128f-79f6-4ede-8d8f-5e9da768136a/download/datos-meteorologicos-diarios-ursumedi-2026.csv",
    "vilaflor": "https://datos.tenerife.es/ckan/dataset/981ea164-b932-4294-96fe-f8878fbdf909/resource/bc3a1d1b-64b7-4ca2-b857-ee07dfe9fabf/download/datos-meteorologicos-diarios-vilaflor-2026.csv",
    "pinalth": "https://datos.tenerife.es/ckan/dataset/8ef5a3c2-ff9f-486b-b59b-e20a00e0ca3e/resource/b53ed104-757b-4e64-a6d7-07528a3d9086/download/datos-meteorologicos-diarios-pinalth-2026.csv",
    "victoth": "https://datos.tenerife.es/ckan/dataset/3ecdbed7-aeb0-49eb-9e8d-fb7783e45988/resource/4dccbf35-602d-490e-acf4-b00f04a0ed37/download/datos-meteorologicos-diarios-victoth-2026.csv",
    "trevejos": "https://datos.tenerife.es/ckan/dataset/d85602dd-1e13-4025-9c9c-f6ac49f5ebac/resource/cc5363d7-1652-4221-8803-d16ff4a3f8aa/download/datos-meteorologicos-diarios-imetos_trevejos-2026.csv",
    "menath": "https://datos.tenerife.es/ckan/dataset/6398fcf5-c606-4004-82ad-d5c98e73afac/resource/f8b5ed85-1950-4110-8a69-9b9ec2aac3da/download/datos-meteorologicos-diarios-menath-2026.csv",
    "anavisth": "https://datos.tenerife.es/ckan/dataset/43a33ddd-96d6-4ef1-ba1f-2eb2d061bcf3/resource/d7faa207-5688-4d86-816d-9a6e887411de/download/datos-meteorologicos-diarios-anavisth-2026.csv",
    "hoyosth": "https://datos.tenerife.es/ckan/dataset/5337dd46-58aa-4ecf-b3a4-014593d61c38/resource/a23ff0a6-6b5c-4d98-9573-74de65c6179c/download/datos-meteorologicos-diarios-hoyosth-2026.csv",
    "helecho1": "https://datos.tenerife.es/ckan/dataset/da47c394-b961-4e98-9b89-6e17d4b743b6/resource/cfd478bb-abf9-46bc-82a1-1d3f925529d4/download/datos-meteorologicos-diarios-helecho1-2026.csv",
    "smigth": "https://datos.tenerife.es/ckan/dataset/17449dda-f999-4955-a2c0-94b883516d61/resource/d11c2e75-6386-4086-bff0-e396c36c101c/download/datos-meteorologicos-diarios-smigth-2026.csv",
    "ursubaja": "https://datos.tenerife.es/ckan/dataset/9bff25ce-767e-4f5d-842d-b7b9e3b35388/resource/f18ab292-a830-4a1d-8aab-df7473276cd6/download/datos-meteorologicos-diarios-ursubaja-2026.csv",
    "ursulath": "https://datos.tenerife.es/ckan/dataset/3b0d6f10-8ce9-48c8-9264-2b4ced99496f/resource/11f420f0-126a-4a41-b405-c5bf8ddc392e/download/datos-meteorologicos-diarios-ursulath-2026.csv",
    "icor": "https://datos.tenerife.es/ckan/dataset/42d3203b-9349-4888-b1a2-ae60880ecc74/resource/15750d99-bbcd-48e6-b4d0-e81268125c75/download/datos-meteorologicos-diarios-icor-2026.csv",
    "arico01": "https://datos.tenerife.es/ckan/dataset/041e54d3-8d2a-4d48-b7a4-9bce28a12d8f/resource/c6257a22-8f72-47b8-9e00-38f8b0e59594/download/datos-meteorologicos-diarios-arico_01-2026.csv",
    "laquinta": "https://datos.tenerife.es/ckan/dataset/ea8d93b7-40fd-4b3b-a6f9-441a8804aaad/resource/f5e1efa1-ed37-4a18-ae68-86ab158e3a94/download/datos-meteorologicos-diarios-laquinta-2026.csv",
    "guiasi01": "https://datos.tenerife.es/ckan/dataset/12810866-bd1b-47d7-b66e-0547d340abc8/resource/7466d2e5-9c6f-44df-b2a8-bd67cde2dbec/download/datos-meteorologicos-diarios-guiais01-2026.csv",
    "matanth": "https://datos.tenerife.es/ckan/dataset/aec22058-b33e-4338-ac78-d17d7041d373/resource/80698f8a-f83c-411a-a903-321f76b24015/download/datos-meteorologicos-diarios-matanth-2026.csv",
    "aguamansama": "https://datos.tenerife.es/ckan/dataset/6e1d97c8-6a2d-4ac5-a09f-0ae80225a882/resource/519902ac-0b61-46d3-9f24-82e5df16c1b8/download/datos-meteorologicos-diarios-aguamansa_ma-2026.csv",
    "bvista02": "https://datos.tenerife.es/ckan/dataset/2a0ac1d7-855c-4f51-9f46-b7fb15732f23/resource/4f733e33-d084-4133-baf4-9ee0a07f5992/download/datos-meteorologicos-diarios-bvista02-2026.csv",
    "palmath": "https://datos.tenerife.es/ckan/dataset/c6a63fb0-6032-467f-817c-ad46145580fd/resource/f83f2d2a-a695-48b4-b1aa-afde43fff1b3/download/datos-meteorologicos-diarios-palmath-2026.csv",
    "guan1ha1": "https://datos.tenerife.es/ckan/dataset/24970284-27bf-4ae0-a715-61e48db3ba2e/resource/e8bb3efe-54d5-48d2-8ef0-9c7f62a83602/download/datos-meteorologicos-diarios-guan1ha1-2026.csv",
    "galecubo": "https://datos.tenerife.es/ckan/dataset/49e3c192-e6d7-4e89-b6de-44b78343c5be/resource/fa49605c-f125-4fe1-b2bd-0a6f9dec151f/download/datos-meteorologicos-diarios-galecubo_n-2026.csv",
    "ratino01": "https://datos.tenerife.es/ckan/dataset/72eb4159-cd54-4002-b92a-5a209360829c/resource/89adb27f-1dca-4a07-b8b0-72a86aebbf81/download/datos-meteorologicos-diarios-ratino-01-2026.csv",
    "badajth": "https://datos.tenerife.es/ckan/dataset/2c301677-996d-4933-ac93-50b8a1f4e245/resource/a3a041f4-e8f3-4c99-a131-1b109028393e/download/datos-meteorologicos-diarios-badajth-2026.csv",
    "laguna": "https://datos.tenerife.es/ckan/dataset/23ae1037-c825-40b7-85ce-237e8c013f10/resource/03f428cb-c6ef-4223-9d20-8c918e568cb6/download/datos-meteorologicos-diarios-laguna-2026.csv",
    "tejina01": "https://datos.tenerife.es/ckan/dataset/c4c90974-d1ba-47c7-8159-18a0a266b4f1/resource/557def74-3fbe-41a8-a1bc-b0cc62aa3542/download/datos-meteorologicos-diarios-tejina01-2026.csv",
    "realeth": "https://datos.tenerife.es/ckan/dataset/c4a896e9-bec2-4fef-acd6-5d9f52274d4f/resource/9dabbad0-f618-4a19-bda5-32debb7ad783/download/datos-meteorologicos-diarios-realeth_n-2026.csv",
    "orotav01": "https://datos.tenerife.es/ckan/dataset/d7f76055-5199-406a-8e2f-317b4c0a3044/resource/9759483d-c06d-4991-b6b9-6cac26fb2faa/download/datos-meteorologicos-diarios-orotav01-2026.csv",
    "alcala": "https://datos.tenerife.es/ckan/dataset/4b14512a-a5f8-423b-b821-5855395eaeb5/resource/f24dc285-e6a4-43c0-8b02-022b75f36870/download/datos-meteorologicos-diarios-alcala-2026.csv",
    "hoyagrande": "https://datos.tenerife.es/ckan/dataset/41ddcb9e-c00e-4eb7-a83f-0d93dd6b2134/resource/3bcf63e9-513a-4123-9dec-a728e12e2b79/download/datos-meteorologicos-diarios-hoya_grande-2026.csv",
    "gaitero": "https://datos.tenerife.es/ckan/dataset/d80f40b5-14de-45e7-8243-577bb9f42de8/resource/0e655e8a-b8b4-445b-abf8-9b7dc32c650c/download/datos-meteorologicos-diarios-gaitero_ma-2026.csv",
    "chavao": "https://datos.tenerife.es/ckan/dataset/9fb089b1-beb8-4221-b01a-446830c88c7d/resource/410b75b1-184e-42d1-b3b8-c792ac6e0fff/download/datos-meteorologicos-diarios-chavao_ma-2026.csv",
    "picacho": "https://datos.tenerife.es/ckan/dataset/56da6c5b-c118-4f68-b2b3-070b0ff88176/resource/a3e3a6f8-f0fc-4ea7-90bc-3b09c6170367/download/datos-meteorologicos-diarios-picacho_ma-2026.csv",
    "santacruz": "https://datos.tenerife.es/ckan/dataset/ef37ec79-7bf3-45a4-b617-00afa8ba219d/resource/bcc16653-b716-4d5a-a2ed-08cdd722500d/download/datos-meteorologicos-diarios-santa_cruz-2026.csv",
    "taganana": "https://datos.tenerife.es/ckan/dataset/cbd4fc92-e465-4b2a-a47b-d271dda7941d/resource/d1d2d1f9-5147-4f0c-89f2-66c40e8a27e3/download/datos-meteorologicos-diarios-taganana-2026.csv",
    "bailadero": "https://datos.tenerife.es/ckan/dataset/b07c2ed8-4dc0-44df-9d45-8c236dbb222c/resource/8564dadb-4db6-4950-a59f-516eff55d8a7/download/datos-meteorologicos-diarios-bailadero-2026.csv",
    "ravelo01": "https://datos.tenerife.es/ckan/dataset/dd170327-a63c-480c-8c1d-1d56e7c40d97/resource/41fcda29-ee18-435a-b192-8b5d5630b93b/download/datos-meteorologicos-diarios-ravelo01-2026.csv",
    "galletas": "https://datos.tenerife.es/ckan/dataset/bc4d2d48-d710-4637-b139-a21453e2cd47/resource/e673cd8d-1f3e-429e-8fb5-ef5bc9777aab/download/datos-meteorologicos-diarios-galletas-2026.csv",
    "topoma": "https://datos.tenerife.es/ckan/dataset/f5e5f8e0-18a9-44bf-8e79-6c5eea1deff4/resource/d554f9d0-4456-44a3-8b93-eb5bb82d1b28/download/datos-meteorologicos-diarios-topo_ma-2026.csv",
    "tegueste": "https://datos.tenerife.es/ckan/dataset/3dc5106c-2bdb-4868-95b8-1f448636974d/resource/10c82f05-b57d-42db-ba43-b1a2755772f4/download/datos-meteorologicos-diarios-tegueste-2026.csv"
}

Path("data").mkdir(exist_ok=True)

for nombre, url in estaciones.items():

    ruta = Path("data") / f"{nombre}.csv"

    if ruta.exists():
        continue

    try:
        df = pd.read_csv(url)
        df.to_csv(ruta, index=False)
        print(f"Descargado: {nombre}")

    except Exception as e:
        print(f"Error en {nombre}: {e}")


#Carpeta donde se encuentran los CSV de las estaciones
carpeta = Path(__file__).resolve().parent / "data"

for archivo in sorted(carpeta.glob("*.csv")):

    df = pd.read_csv(
        archivo,
        parse_dates=["fecha_observacion"]
    )

    estaciones[archivo.stem] = df
    globals()[f"df_{archivo.stem}"] = df

lista_estaciones = list(estaciones.values())