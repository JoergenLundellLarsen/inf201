#  collaborators  Jørgen Lundell Larsen, Haakon Risbråthe, Ole Grønbrekk
def read(path):
    seperator = ";"

    with open(path, encoding="latin-1") as f:
        weather_data = []
        header_line = f.readline().strip().split(seperator)

        for line in f:
            line = line.strip()
        
            splitted = line.split(seperator)
           

            #fikser dato
            dato_kol = splitted[0].split(".")
            ny_dato_kol = "-".join(reversed(dato_kol))

            # lager dict som blir satt sammen med header samt datoen blir lagt til i foran i dicten
            #som måtte bli tatt ut for å oppfylle kravene til oppgaven. yyyy-mm-dd
            row = dict(zip(header_line, [ny_dato_kol] + splitted[1:]))
            weather_data.append(row)

        return weather_data


data = read("weather_umb_2012.csv")

for row in data:
    for header, value in row.items():
        print(f"{header:<30}: {value}")
    print("-" * 50)

