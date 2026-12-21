# Approach 1
from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        """
            hand = [1,2,4,2,3,5,3,4], groupSize = 4 - true
            len(hand) = 8
            8 % 4 = 0 - even - solution is possible

            sort hand
            [1,2,2,3,3,4,4,5] - each distinct # increases by 1, solution is possible

            card - counts:
            1 - 1
            2- 2
            3 - 2
            4 - 2
            5 - 1

            1 (need 1)
                1,2,3,4
                counts becomes ([1,0], [2,1], [3,1], [4,1])
            2 (need 1)
                2,3,4,5
                counts becomes ([1,0], [2,0], [3,0], [4,0], [5,0])
            3
                need =0, skip
            4   need = 0, skip
            5, need = 0, skip
            end return True
            hand = [1,3,4,2,3,5,3,4], groupSize = 4 - false

            1 - 1
            2- 1
            3 - 3
            4 - 2
            5 - 1

            1 (need 1)
                1,2,3,4
                counts becomes ([1,0], [2,0], [3,2], [4,1])
            2 (need 0) - skip
            3 (need 2)
                3,4,5,6
                    6 does not exist, return False
        """
        if len(hand) % groupSize != 0:
            return False

        counts = Counter(hand)

        for card in sorted(counts.keys()):
            need = counts[card]
            if need > 0:
                for i in range(groupSize):
                    if counts[card + i] < need:
                        return False
                    counts[card + i] -= need
        return True

        """
            hand=[1,1,2,2,3,3], groupSize=3

            counts:
            [1,2],[2,2][3,2]

            1(need 2)
             1,2,3. counts:[1,0],[2,0],[3,0],

            hand=[1,1,2,3,3,3], groupSize=3 -> false
            counts:
            [1,2],[2,1][3,2]
            1 (need 2)
                1,2
                    2 only has 1 which is < 2 needed - return false
        """