import asyncio
import random

async def satellite(sat_id, telemetry_queue):

    while True:
        try:
            if random.random() < 0.05:
                raise RuntimeError(f"Satellite malfunction!")

            telemetry = (sat_id, random.randint(35, 42))
            await telemetry_queue.put(telemetry)

            await asyncio.sleep(random.uniform(1, 3))

        except Exception as e:
            print(f"SAT-{sat_id}: ERROR - {e}")
            await asyncio.sleep(2)
            print(f"SAT-{sat_id}: RECOVERED")

async def process_telemetry(telemetry_queue):
    while True:
        telemetry = await telemetry_queue.get()

        print(telemetry)

        telemetry_queue.task_done()

async def main():
    satellite_tasks = []
    queue = asyncio.Queue()

    for i in range(10):
        task = asyncio.create_task(satellite(i, queue))
        satellite_tasks.append(task)

    processor_task = asyncio.create_task(process_telemetry(queue))

    await asyncio.gather(*satellite_tasks, processor_task)

asyncio.run(main())