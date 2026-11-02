from collections import defaultdict

class TweetCounts:

    def __init__(self):
        self.tweets = defaultdict(list)

    def recordTweet(self, tweetName: str, time: int) -> None:
        self.tweets[tweetName].append(time)

    def getTweetCountsPerFrequency(
        self,
        freq: str,
        tweetName: str,
        startTime: int,
        endTime: int
    ) -> List[int]:
        intervals = {
            "minute": 60,
            "hour": 3600,
            "day": 86400
        }

        size = intervals[freq]
        count = (endTime - startTime) // size + 1
        result = [0] * count

        for time in self.tweets[tweetName]:
            if startTime <= time <= endTime:
                result[(time - startTime) // size] += 1

        return result