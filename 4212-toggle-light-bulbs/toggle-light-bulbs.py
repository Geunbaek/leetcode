class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on_bulbs = set()

        for bulb in bulbs:
            if bulb not in on_bulbs:
                on_bulbs.add(bulb)
            else:
                on_bulbs.remove(bulb)

        return sorted(on_bulbs)