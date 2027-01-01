class Solution:
    def readBinaryWatch(self, turnedOn: int) -> list[str]:
        ans = []

        for h in range(12):
            for m in range(60):

                hour_leds = bin(h).count('1')
                min_leds = bin(m).count('1')

                if hour_leds + min_leds == turnedOn:
                    ans.append(str(h) + ":" + str(m).zfill(2))

        return ans