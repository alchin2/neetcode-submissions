class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
            
        count = Counter(hand)
        hand.sort()
        
        for card in hand:
            if count[card] == 0:
                continue
                
            for i in range(groupSize):
                curr = card + i
                if count[curr] == 0:
                    return False
                count[curr] -= 1
                
        return True
