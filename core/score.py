class Score:

    def __init__(self):

        self.points = 0
        self.hits = 0
        self.misses = 0
        self.combo = 0
        self.max_combo = 0


    def hit(self):

        self.hits += 1
        self.combo += 1

        if self.combo > self.max_combo:
            self.max_combo = self.combo


        # más puntos por racha
        multiplier = 1 + (self.combo // 10)

        self.points += 100 * multiplier



    def miss(self):

        self.misses += 1
        self.combo = 0



    def get_accuracy(self):

        total = self.hits + self.misses

        if total == 0:
            return 100

        return (self.hits / total) * 100



    def reset(self):

        self.points = 0
        self.hits = 0
        self.misses = 0
        self.combo = 0
        self.max_combo = 0