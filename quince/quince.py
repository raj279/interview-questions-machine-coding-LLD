class BananaSearch:
    def __init__(self):
        pass

    def eatBananas(self, piles, hours):
        n=len(piles)
        minb = 1
        maxb = -1
        for b in piles:
            maxb = max(maxb, b)
        ans = maxb
        while(minb<maxb):
            speed = (minb+maxb)//2
            h=0
            for b in piles:
                h+=b/speed if b%speed==0 else b//speed +1
            if h<=hours:
                ans=min(ans,speed)
                maxb=speed-1
            elif h > hours:
                minb=speed+1


        print(ans)
    
b = BananaSearch()
b.eatBananas( [3,6,7,11], 8)
b.eatBananas(  [30,11,23,4,20], 5)
b.eatBananas(  [30,11,23,4,20], 6)
b.eatBananas( [5, 10, 3], 4)

# max bananas = N
# size of areay :
# TC : O(n*log(N))
# SC : O(1)
