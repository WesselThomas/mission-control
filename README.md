# mission-control

Hobby project for learning and playing with asyncio that mocks a satellite controller that receives constant data from several satellites.



1 - introduce\_queue.py



First script that simulates satellites that supply the satellite controller with information.

The main concept applied here is letting the satellites supply their information asynchronous to the queue and not in a sequential fashion.





2 - error\_handling.py



Here we add the possibility that a satellite either encounters an error in its process, or takes too long to gather its information causing a timeout.

In this script, we insert error handling per satellite so the entire controller does not crash if a single satellite encounters an error/timeout.



3 - semaphore.py



Here we add the situation with x given satellites, that only y satellites (y < x) are allowed to send data to the satellite controller. 

We include a semaphore limiting y satellites at a time to communicate telemetry.

