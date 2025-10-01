#  collaborators  Jørgen Lundell Larsen, Haakon Risbråthe, Ole Grønbrekk


def head(filename, n=5):
    with open(filename, encoding="utf-8") as f:
        for i in range(n):
            line = f.readline()
            if not line:  #stoppug if file has fewer than n lines
                break
            print(line, end="")


def tail(filename, n=5):

    with open(filename, encoding="latin-1") as f:
        lines = f.read().splitlines()  #file into a list
        last_lines = lines[-n:]        #take out last n
        for line in last_lines:
            print(line)

fil = "weather_umb_2012.csv" #just a testfile
tail(fil)
