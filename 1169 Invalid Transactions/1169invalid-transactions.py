from collections import defaultdict

class Solution:
    def invalidTransactions(self, transactions: List[str]) -> List[str]:
        records = []
        groups = defaultdict(list)

        for transaction in transactions:
            name, time, amount, city = transaction.split(",")
            record = (name, int(time), int(amount), city, transaction)
            records.append(record)
            groups[name].append(record)

        result = []

        for name, time, amount, city, transaction in records:
            invalid = amount > 1000

            if not invalid:
                for other in groups[name]:
                    if (
                        other[3] != city
                        and abs(other[1] - time) <= 60
                    ):
                        invalid = True
                        break

            if invalid:
                result.append(transaction)

        return result