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

# Topic : Queue
# Message
# pub: queueClient.send(topicName, message)
# sub: queueClient.notify(topicName)
from collections import deque, defaultdict
class Message:
    def __init__(self, message:str, producerName:str):
        self.messageStr = message
        self.sentBy = producerName

class Topic:
    def __init__(self):
        self.queue = deque()

    def push(self, message:Message):
        self.queue.append(message)

    def pop(self):
        if len(self.queue>0):
            element = self.queue.pop()
            return element
        raise FileNotFoundError("no more elements in queue")

class MessageBroker:

    def __init__(self):
        self.TopicToConsumersMap = defaultdict(list)
        self.ConsumerToTopicsMap = defaultdict(list)

    def registerPublisher(self):
        pass
        
    def createTopiC(self) -> Topic:
        topic = Topic()
        self.TopicToConsumersMap[topic] = []
        return topic
            
    def subscribe(self, consumer:Consumer, topic:Topic):
        #print(consumer, topic)
        self.TopicToConsumersMap[topic].append(consumer)
        self.ConsumerToTopicsMap[consumer].append(topic)
        #print(self.TopicToConsumersMap)
    
    def push(self, topic:Topic, message:Message):
        #print("topic",topic,"message",message)
        for consumer in self.TopicToConsumersMap[topic]:
            consumer.notify(message)
        topic.push(message)
    
    def pull(self, consumer, topic=None):
        if topic and consumer in self.ConsumerToTopicsMap:
            return topic.pop()
        for topic in self.TopicToConsumersMap:
            return topic.pop()

class Producer:
    
    def __init__(self, messageBroker:MessageBroker, producerName):
        self.producerName = producerName
        self.topicsList = []
        self.messageBroker = messageBroker

    def push(self, message:Message, topic:Topic = None):
        self.messageBroker.push(topic, message)

class Consumer:
    
    def __init__(self, messageBroker:MessageBroker, consumerName:str):
        self.topicsList = []
        self.messageBroker = messageBroker
        self.consumerName = consumerName

    def subscribe(self, topics = []):
        for topic in topics:
            self.messageBroker.subscribe(self, topic)
    
    def notify(self, message:Message):
        print("Print message in consumer:",self.consumerName,". Message from: ",message.sentBy, "is:", message.messageStr)

mb = MessageBroker()    
p1 = Producer(mb, "p1")
p2 = Producer(mb, "p2")
topic = mb.createTopiC()  
message = Message("first","p1")
message1 = Message("first","p2")
c1 = Consumer(mb, "c1")
c2 = Consumer(mb, "c2")
c1.subscribe([topic])
c2.subscribe([topic])
p1.push(topic=topic,message=message)
p2.push(topic=topic,message=message1)
