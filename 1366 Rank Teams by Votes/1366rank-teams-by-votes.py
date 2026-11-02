from collections import defaultdict

class Solution:
    def rankTeams(self, votes: List[str]) -> str:
        if not votes:
            return ""

        teams = votes[0]
        counts = defaultdict(lambda: [0] * len(teams))

        for vote in votes:
            for i, team in enumerate(vote):
                counts[team][i] += 1

        return "".join(
            sorted(teams, key=lambda team: ([-x for x in counts[team]], team))
        )