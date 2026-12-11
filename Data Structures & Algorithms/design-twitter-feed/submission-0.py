class Twitter:

    def __init__(self):
        self.dic = {}
        self.counter = 1
        self.follows = {}

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId in self.dic:
            heapq.heappush(self.dic[userId], ( -self.counter, tweetId))
            self.counter+=1
        else:
            self.follows.setdefault(userId, set()).add(userId)
            self.dic[userId] = []
            heapq.heappush(self.dic[userId], (-self.counter, tweetId))
            self.counter+= 1
        return

    def getNewsFeed(self, userId: int) -> List[int]:
        ret = []
        heap = []
        for follower in self.follows.get(userId, set()):
            if follower in self.dic: 
                for post in heapq.nsmallest(10, self.dic[follower]):
                    heapq.heappush(heap, post)

        while heap and len(ret) < 10:
            ret.append(heapq.heappop(heap)[1])

        return ret

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows.get(followerId, set()).discard(followeeId)