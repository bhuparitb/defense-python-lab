from oop_basic import Equipment

class CommunicationDevice(Equipment):
    def __init__(self, asset_id, name, freq):
        super().__init__(asset_id, name)
        self.frequency = freq

    def report(self):   # override
        base = super().report()
        return f"{base} - ความถี่ {self.frequency} MHz"

d = CommunicationDevice("EQ-010", "วิทยุสนาม", 146.5)
print(d.report())   