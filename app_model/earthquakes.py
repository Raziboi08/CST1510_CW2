"""A class for analysing earthquake records on the dashboard."""


class EarthquakeAnalysis:
    def __init__(self, records):
        self.records = records

    def count(self):
        return len(self.records)

    def average(self, column):
        return self.records[column].mean()

    def highest(self, column):
        return self.records[column].max()

    def average_by(self, category, column):
        return self.records.groupby(category)[column].mean()
