# 21-m
class MusicPlayer:
    def __init__(self, song):
        self.song = song

    def play(self):
        print(f"{self.song} chalinyapdi")

    def stop(self):
        print(f"To'xtatildi")


m1 = MusicPlayer("We are the people.mp3")
m1.play()
m1.stop()

# 22-m
class Fan:
    def __init__(self, speed):
        self.speed = speed

    def increase(self):
        print(f"{self.speed} Tezlik oshdi")

    def decrease(self):
        print(f"Tezlik kamaydi")


m1 = Fan(112)
m1.increase()
m1.decrease()
