class FootballTeam:
    def __init__(self, team_name: str, coach: str) -> None:
        self.team_name = team_name
        self.coach = coach
        self.players: list[dict] = []

    def add_player(
        self,
        name: str,
        position: str,
        number: int,
        age: int,
        nationality: str,
    ) -> None:
        for player in self.players:
            if player["number"] == number:
                print(f"შეცდომა: {number} ნომრიანი მოთამაშე უკვე არსებობს გუნდში.")
                return

        player = {
            "name": name,
            "position": position,
            "number": number,
            "age": age,
            "nationality": nationality,
        }
        self.players.append(player)
        print(f"მოთამაშე '{name}' (#{number}) დაემატა გუნდში.")

    def remove_player(self, number: int) -> None:
        for i, player in enumerate(self.players):
            if player["number"] == number:
                removed = self.players.pop(i)
                print(f"მოთამაშე '{removed['name']}' (#{number}) წაიშალა გუნდიდან.")
                return
        print(f"მოთამაშე #{number} ნომრით ვერ მოიძებნა.")

    def update_player(self, number: int, key: str, value) -> None:
        for player in self.players:
            if player["number"] == number:
                player[key] = value
                print(f"#{number} მოთამაშეს განუახლდა ველი '{key}': {value}")
                return
        print(f"მოთამაშე #{number} ნომრით ვერ მოიძებნა.")

    def show_team_info(self) -> None:
        print(f"\n=== {self.team_name} ===")
        print(f"მწვრთნელი: {self.coach}")
        print(f"მოთამაშეების რაოდენობა: {len(self.players)}")
        if not self.players:
            print("სია ცარიელია.")
            return

        for player in self.players:
            print(f"  - {player}")

    def show_player_info(self, number: int) -> None:
        for player in self.players:
            if player["number"] == number:
                print(f"\nინფორმაცია მოთამაშეზე #{number}:")
                for k, v in player.items():
                    print(f"  {k}: {v}")
                return
        print(f"მოთამაშე #{number} ნომრით ვერ მოიძებნა.")


# ტესტირება
team = FootballTeam("Tbilisi United", "Giorgi Beridze")

team.add_player("Luka Kapanadze", "Forward", 9, 24, "Georgia")
team.add_player("David Maisuradze", "Midfielder", 8, 27, "Georgia")
team.add_player("Mateo Silva", "Defender", 4, 29, "Spain")

team.update_player(9, "goal", 1)
team.show_player_info(9)
team.show_team_info()

team.remove_player(8)
team.show_team_info()