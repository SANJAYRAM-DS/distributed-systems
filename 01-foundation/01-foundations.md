Distributed System:
    A distributed system is a system where multiple computers (nodes/machines) work together and appear to user as one single system

Example: Google Search: you search query 
    n number of machines works together
    - web service receives requests
    - Search index servers finds pages
    - Ranking models rank results
    - cache servers speed things up
    - Database servers store data
    but it feels like one system

Goals:
    - Scalibility
    - Availability
    - Reliability / Fault Tolerance
    - Low Latency
    - Resource Sharing

Scaling - increasing system capacity so it can handle more requests

Vertical(Scale up) VS Horizontal Scaling(Scale out):

Vertical Scaling - Increase resource of one machine -> upgrade RAM, CPU, SSD, etc...

Horizontal Scaling - add more machines and distributed workload

Types of Distributed Systems
    - Client-Server
    - Peer-to-Peer
    - Cluster
    - Cloud-based Distributed Systems

Client-Server Architecture:
    - A distributed system where Client request services/resources and Servers provide service/resource
    - like client -> Request, Server -> Response

Example: Banking App
    Client: displays balance
    Server: stores money records, verifies login, processes transfer

    Why not store balance on phone?
    Because: It's easy to tamper, insecure

Peer-to-Peer:
    - A distributed system where every node can act as both client and server - no central server required

Cluster Systems:
    - A group of tightly connected machined working together as one system
    - Centrally managed

Cloud Distributed Systems:
    - A Cloud Distributed System is a distributed system built using cloud infrastructure.

Network Basics:
    - IP
    - Ports
    - TCP
    - UDP

IP(Internet Protocol):
    An IP address is a unique network address assigned to a machine

    every distributed system constantly communicate - Each machine has a IP - without IP no routing no distributed system

    Public VS Private IP
    Public: Visible on internet like youtube.com
    Private: Used inside local network

Ports:
    A Port identifies a specific process/service running on a machine like on which port a specific application is running

    eg: in distributed system => Auth service runs on port 8080, payment runs on port 8081, etc

TCP(Transmission Control Protocol)
    TCP is a communication protocol that provides reliable delivery, ordered delivery, error checking - TCP makes sure data reaches destination correctly
    Features:
    - Connection-oriented: before sending data connection is established - use 3-way handshake
    - Ordered delivery -> if sent 1,2,3,4 delivery 1,2,3,4 not 1,3,2,4 if one file missing restablish connection
    - Retransmission -> lost package resend files

UDP(User Datagram Protocol)
    UDP is a communication protocol with no connection setup, no delivery guarantee,no ordering guarantee
    sends packet and hope it arrives

consider gaming: should have very low latency if one pocket loss fine next frame arrives
01-foundation-socket-based-chat.py -> a simple client-server connection with socket

HTTP(Hyper Text Transfer Protocol)
    HTTP is a communication protocol used by client and servers to exchange data over the web -> HTTP defines how one machine ask another machine for data

    App --> HTTP Request --> Server
    App <-- HTTP Response <-- Server

HTTP Request is a message sent by client to server to ask something


Request Components:
Methods:
    -GET -Read data
    -POST -Create data
    -PUT -Replace/update data
    -PATCH -Partial Update
    -DELETE -Remove Data

Headers -> Provides extra information about request/response
Headers tells server who you are, content type, auth token, caching rules

Body: optional Payload mostly in POST, PUT, PATCH

HTTP Response
    HTTP Response is server's replay to client

HTTP Status Codes
2xx - success
200 ok
201 created
204 no content

3xx - Redirection
301 - moved permanentaly
302 - Found

4xx - client Error
400 Bad request
401 unauthorized
403 Forbidden
404 Not Found
429 too many request

5xx - server Error
500 internal server error
502 bad gateway
503 server unavailable
504 gateway timeout


| Header         | Purpose     |
| -------------- | ----------- |
| Content-Type   | Body format |
| Authorization  | Auth        |
| Content-Length | Size        |
| Cookie         | Session     |
| Cache-Control  | Cache rules |

mini-http-server.py -> run it - see localhost 8080

Latency
    it is the time taken for one request to complete
    - latency = "How long does one request take
    - latency = response end time - response start time

Throughput
    Throughput is the amount of work completed per unit time
    - Throughput = "How much work can system handle" request/sec or mb/sec, etc
    - Throughput = completed work / time

Availability
    it is the percentage of time a system is operational and able to serve requests successfully
    - Probability the system is working when user needs it
    - Availability = Uptime / TotalTime
uptime - The amount of time the system stays operational

Redundancy -> means keeping backup components so failure of one doesn't kill the system

Fault Tolerance
    Can system continue working even when things fail

    - The ability of a system to continue operating correctly even when some components fail

    - system survives failures without complete breakdown

Fault Tolerance Techniques
- Replication
- Failover - switch backup when primary system fails
- Retry
- Timeout

Server_restart_Simulation.py to show how the health check works a basic one

Replication
    -Having multiple copies of the same data or service across different machines

Types of replication
-Synchronous Replication
    Primary writes data to replicas before confirming success
-Asynchronous Replication
    Primary confirms success immediately
-Active-Passive Replication
    One primary serves traffic, Replicas are standby
-Active-Active:
    Every replicas actively serve traffic

Consistency
    Consistency describes how fresh and synchronized data is across all replicas after an update

Distributed system challenges
-Network failures
    happens when machines cannot communicate reliably
    Types:
        -Pocket loss - loss of data
        -Network delay - message arrives lately
        -Timeout - service waits too long

-Partial failures
    happens when some components fail while others continue working like partial system fails


-split brain
    happens when two or more nodes belive they are the primary leader at same time
    Techniques to resolve
    -Quorum
    -consensus Algorithms
    -Fencing Tokens

Distributed system patterns(Communication Patterns)
-Request/Response
    a communication pattern where one service sends a request and waits for a replay

-Publish/Subscribe
    A messaging pattern where producers publish events, and consumers subscribe to receive them

    sgqc