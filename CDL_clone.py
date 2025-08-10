class PlayerProfile:
    def __init__(self, name, team, age, role, kd, is_aPro, tKills = 0, tDeaths = 0):
        self.name = name
        self.age = age
        self.team = team
        self.kd = kd
        self.role = role
        self.is_aPro = is_aPro
        self.tKills = tKills
        self.tDeaths = tDeaths
    

    def playGames(self, gameMode, score, kills, deaths):
        print(f"{self.name} played a {gameMode} game.")
        print(f"Score: {score}")
        kd = kills / deaths
        print(f"KD : {round(kd, 2)}")

        self.killsToDeath(kills, deaths)


    def killsToDeath(self, kills, deaths):
        self.tKills += kills
        self.tDeaths += deaths
        self.kd = round(self.tKills / self.tDeaths, 2)



Envoy = PlayerProfile("Envoy", "LAT", 25, "SMG", None, True)
print(Envoy.kd)

Envoy.playGames("HP", 2571, 40, 23)
print(Envoy.kd)

Envoy.playGames("SnD", 1583, 10, 2)
print(Envoy.kd)

Envoy.playGames("CTL", 2802, 25, 25)
print(Envoy.kd)