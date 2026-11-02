from collections import defaultdict

class UndergroundSystem:

    def __init__(self):
        self.check_ins = {}
        self.travel_times = defaultdict(lambda: [0, 0])

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.check_ins[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start_station, start_time = self.check_ins.pop(id)
        key = (start_station, stationName)

        self.travel_times[key][0] += t - start_time
        self.travel_times[key][1] += 1

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total, count = self.travel_times[(startStation, endStation)]
        return total / count