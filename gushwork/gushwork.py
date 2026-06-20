# Design and implement a Pub/Sub message queue system that supports FIFO ordering,
#  multiple topics, multiple subscribers per topic, 
# and dead-letter queuing for failed messages.

# Publisher : calls queue.add(topic[])
# Subscriber : calls queue.get(0,topic[])
## pub : sns : sqs(n) : consumer(m)

# topics : [[]]
# client.publishesTo = [0,1,5]
# client.append()

# Publisher : Topic[], publish ; string
# subscriber : Topic : string
# FiFOQueue : publish, subscribe


classes: Message, SubsrciberModel, MessageQueue,  , Topic 






class Message -> id ,payload


class Topic -> name 





class Publisher:
    def __init__(self, topics=[]):
        self.topics = topics

    def addTopic(self, topic):
        self.topics.append(topic)

    def publish(self, topicName : str, el):
        topicName.publish(el)

    def publish(self, el):
        for topic in self.topics:
            topic.publish(el)

class Subscriber:
    def __init__(self,name, topics=[]):
        self.topics = topics
        self.name = name

    def subscribe(self, topicName):
        self.topics.append(topicName)

    def notify(self, el):
        print("s name:"+self.name+" "+el)


class FiFoQueue:
    def __init__(self):
       self.queue = []
       self.publishers = []
       self.subscribers = []
    
    def subscribe(self, topicName):
        self.subscribers.append(topicName)
    
    def publish(self, el):
        self.queue.append(el)
        for s in self.subscribers:
            s.notify(el)

p = Publisher()    
q = FiFoQueue()
s1 = Subscriber("s1")
s2 = Subscriber("s2")
s3 = Subscriber("s3")
p.addTopic(q)
q.subscribe(s1)
q.subscribe(s2)
q.subscribe(s3)

# p.publish(1)
# p.publish(2)

# q = FiFoQueue()

p2 = Publisher()   
q2 = FiFoQueue()
p2.addTopic(q2)
p2.addTopic(q)
p2.publish("p2")
# p -> q -> s1,s2,s3
# p2 ->q,q2 : q -> s1,s2,s3


# from temp import Temp
# class Gushwork:
#     def __init__(self):
#         self.name = Temp()


#     def perform_task(self):
#         print(f"{self.name} is performing a task.")

# Gushwork()