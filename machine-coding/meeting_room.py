# LLD Question: Design Meeting Room Booking System
# Requirements:

# Multiple meeting rooms in a building
# Add meeting rooms with capacity
# Book a room for a time slot
# Same room can be re-booked after the slot ends
# Choose optimal room based on participant count
# Send notification after scheduling
# Add meeting to calendar of host and participants
# Handle concurrent booking (locking to prevent double booking)

# User : host, participant - id, email id, addMeetingToGcal, notifyUser
# Meeting Room : id, capacity, isBooked
# Meeting : meeting id, host, participant, roomid, meeting link
# Gcal : gmail id, meeting:Meeting
# MeetingScheduler
# https://leetcode.com/discuss/post/6894686/quince-interview-experience-sde-2-reject-nrzy/

import random
from enum import Enum
import threading
import time
class User:
    def __init__(self, name:str, email:str):
        self.name = name
        self.email = email
        self.userId = random.randint(100,999)
        self.gcal = GCal(email)
    
    def addToCalender(self, meeting:Meeting):
        self.gcal.addMeeting(meeting)
    
    def notifyUser(self, meeting:Meeting):
        # send msg to device or email. for now print
        print(f"User {self.userId} needs to attend meeting at {meeting.startTime}")

class GCal:
    def __init__(self, email: str):
        self.email = email
        self.meetings: list[Meeting] = []

    def addMeeting(self, meeting:Meeting):
        self.meetings.append(meeting)

class RoomStatus(Enum):
    AVAILABLE = 1
    BOOKED = 2

class TimeSlots:
    _SLOTS = None

    @classmethod
    def getSlots(cls):
        if cls._SLOTS is None:
            hourTime = ["09","10","11","12","13","14","15","16","17"]
            minutesTime = ["00","30"]
            cls._SLOTS = [h+":"+m for h in hourTime for m in minutesTime]
        return cls._SLOTS

class Room:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.roomId = random.randint(10000,99999)
        self.availableSlots = self._initialize_time_slot_map()
        self._lock = threading.Lock()
        # 30 mins slots from 9 am to 6 pm, 0 is available, 1 is booked
    
    def _initialize_time_slot_map(self):
        timeSlotMap = {}
        for timeSlot in TimeSlots.getSlots():
            timeSlotMap[timeSlot] = RoomStatus.AVAILABLE
        return timeSlotMap

    def bookRoom(self, startTime: str, durationInMins:int):
        if durationInMins%30 != 0 or startTime not in TimeSlots.getSlots():
            raise ValueError("not allowed time")
        with self._lock:
            time.sleep(10) # to simulate concurrent booking and locking
            idx = -1
            slots = TimeSlots.getSlots()
            for i,t in enumerate(slots):
                if t == startTime:
                    idx = i
                    j = i
                    while(j < idx + durationInMins // 30):
                        if self.availableSlots[slots[j]] == RoomStatus.BOOKED:
                            return False
                        j+=1
                    break
            
            for i in range(idx,idx+durationInMins//30,1):
                self.availableSlots[slots[i]] = RoomStatus.BOOKED
            return True
                
class Meeting:
    def __init__(self, participants:list[User], startTime:str, dur:int, host:User, room:Room, meetingLink:str):
        self._meetingId = random.randint(100000000,999999999)
        self.startTime = startTime
        self.duration = dur
        self.host = host
        self.participants = participants
        self.room = room
        self.meetingLink = meetingLink


class MeetingScheduler:
    def __init__(self):
        self.capacity_of_available_rooms: list[Room] = []
        self.meetings = {}
    
    def addRoom(self, room:Room):
        self.capacity_of_available_rooms.append(room)
        self.capacity_of_available_rooms.sort(key=lambda x: x.capacity)
        
    def __findAndBookRoom(self, capacity: int, startTime: str, duration:int) -> Room:
        roomToBook = None
        for room in self.capacity_of_available_rooms:
            if room.capacity >= capacity and room.bookRoom(startTime, duration):
                roomToBook = room
                break
        if not roomToBook:
            print(f"Room not found for given capacity: {capacity} and time slot: {startTime}")
            return
        return roomToBook
    
    def createMeeting(self, startTime:str, durationInMins: int, host:User, participants: list[User]):
        # meet link - call zool api
        room = self.__findAndBookRoom(len(participants), startTime, durationInMins)
        if not room:
            return
        staticMeetingLink =  "https://zoom.com/"+str(random.randint(100000000,999999999))
        meeting = Meeting(participants, startTime, durationInMins, host, room, staticMeetingLink)
        self.meetings[meeting._meetingId] = meeting
        print(f"Meeting created in room:{meeting.room.roomId} with capacity:{meeting.room.capacity} and meeting link: {meeting.meetingLink}")
        for participant in participants:
            participant.addToCalender(meeting)
            participant.notifyUser(meeting)
        return

meetingScheduler = MeetingScheduler()
room1 = Room(1)
room2 = Room(3)
room3 = Room(5)
meetingScheduler.addRoom(room1)
meetingScheduler.addRoom(room2)
meetingScheduler.addRoom(room3)

host = User("raj", "raj@gmail.com")
p1 = User("foo", "foo@gmail.com")

# meetingScheduler.createMeeting("10:00",30, host, participants=[host,p1])
# meetingScheduler.createMeeting("10:30",30, host, participants=[host,p1])
# meetingScheduler.createMeeting("10:00",30, host, participants=[host,p1])
# meetingScheduler.createMeeting("10:00",30, host, participants=[host,p1])
# meetingScheduler.createMeeting("13:00",60, host, participants=[host,p1])
# meetingScheduler.createMeeting("13:30",30, host, participants=[host,p1])

def try_book_conccurrent(label, start, duration):
    print(f"\n[{label}] Attempting to book {start} for {duration} mins")
    meetingScheduler.createMeeting(start, duration, host, participants=[host, p1])
    print(f"[{label}] Done")

# Simulate 5 concurrent requests for the same slot
threads = []
for i in range(5):
    t = threading.Thread(target=try_book_conccurrent, args=(f"Thread-{i}", "13:00", 60))
    threads.append(t)

for t in threads:
    t.start()

for t in threads:
    t.join()